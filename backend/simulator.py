from unicorn import (
    Uc, UcError, UC_ARCH_ARM64, UC_MODE_ARM, UC_HOOK_MEM_WRITE, UC_HOOK_MEM_READ,
    UC_HOOK_MEM_INVALID, UC_ERR_FETCH_PROT, UC_ERR_FETCH_UNMAPPED, UC_MEM_WRITE,
    UC_MEM_READ_UNMAPPED, UC_MEM_READ_PROT, UC_MEM_WRITE_UNMAPPED, UC_MEM_WRITE_PROT,
    UC_PROT_READ, UC_PROT_WRITE, UC_PROT_EXEC,
)
from unicorn import UC_HOOK_CODE, UC_ERR_FETCH_UNMAPPED as FETCH_UNMAPPED
import unicorn.arm64_const as reg
import threading
import time

import errors
import linker
from assembler import STACK_START, STACK_END, TEXT_START, assemble_program, page_size
from heap import (
    HEAP_SIZE, HEAP_START, LIBRARY_END, LIBRARY_START, LIBRARY_SYMBOLS, Heap, HeapError, labs,
)
from instruction_parser import parse_instruction
from library_io import InputProtocolError, LibraryMemory, Stdio, WaitingForInput, isspace
from pointer_registers import PC as PC_INDEX, SP as SP_INDEX, pointer_registers_after

LIBRARY_TARGETS = {address: name for name, address in LIBRARY_SYMBOLS.items()}

# A runaway recursion never returns, and every recorded step keeps a snapshot
# of every live call, so an uncapped depth makes the trace grow with the square
# of the step count. The simulated stack is 4 KiB, which a real recursive
# function exhausts well before this depth.
MAX_CALL_DEPTH = 256

# A linked program runs the C code it is part of between the student's
# instructions, unrecorded. These bound that code, and the unrecorded rest of
# a run that outlasts the trace, by wall-clock time: a correct fib.c run with
# its stress tests takes about a second.
HARNESS_TIMEOUT_SECONDS = 10
# A correct BigInt_add finishes in milliseconds even on the largest BigInt,
# so one call still running after this long is a loop that never ends.
STUCK_SECONDS = 1.0
# The callee-saved registers a caller relies on, as indices into a state.
CALLEE_SAVED = tuple(range(19, 30)) + (31,)
RET = (0xD65F03C0).to_bytes(4, 'little')


class ProgramExit(Exception):
    """The program called exit(status)."""

    def __init__(self, status):
        super().__init__(status)
        self.status = status


class HarnessTimeout(Exception):
    """The unrecorded part of a linked run did not finish in time."""


def error_status(error):
    """Wrap a structured error as a trace status, keeping the flat fields."""
    status = {'state': 'error', 'error_info': error, 'error': errors.legacy_text(error)}
    parts = errors.legacy_parts(error)
    if parts:
        status['error_parts'] = parts
    if error.get('line') is not None:
        status['line'] = error['line']
    return status


def heap_layout(program):
    """(start, size) of the heap: a linked program's C code needs a larger one."""
    harness = getattr(program, 'harness', None)
    if harness is not None:
        return harness.heap_start, harness.heap_size
    return HEAP_START, HEAP_SIZE


def all_sections(program):
    harness = getattr(program, 'harness', None)
    return program.sections + (harness.program.sections if harness is not None else ())


# Named for messages, so a fault can say which region an address lands in.
def memory_region_names(program):
    start, size = heap_layout(program)
    return tuple(
        [(section.address, section.address + section.size, section.name)
         for section in program.sections if section.size]
        + [(STACK_START, STACK_END, 'the stack'), (start, start + size, 'the heap')]
    )


# The invalid-access kinds Unicorn reports, mapped to the word used in messages.
FAULT_KINDS = {
    UC_MEM_READ_UNMAPPED: 'read', UC_MEM_READ_PROT: 'read',
    UC_MEM_WRITE_UNMAPPED: 'write', UC_MEM_WRITE_PROT: 'write',
}

# Dictionary that maps register name to its Unicorn register identifier (just for simplicity)
registers = {
    'x0':reg.UC_ARM64_REG_X0,
    'x1': reg.UC_ARM64_REG_X1,
    'x2': reg.UC_ARM64_REG_X2,
    'x3': reg.UC_ARM64_REG_X3,
    'x4': reg.UC_ARM64_REG_X4,
    'x5': reg.UC_ARM64_REG_X5,
    'x6': reg.UC_ARM64_REG_X6,
    'x7': reg.UC_ARM64_REG_X7,
    'x8': reg.UC_ARM64_REG_X8,
    'x9': reg.UC_ARM64_REG_X9,
    'x10': reg.UC_ARM64_REG_X10,
    'x11': reg.UC_ARM64_REG_X11,
    'x12': reg.UC_ARM64_REG_X12,
    'x13': reg.UC_ARM64_REG_X13,
    'x14': reg.UC_ARM64_REG_X14,
    'x15': reg.UC_ARM64_REG_X15,
    'x16': reg.UC_ARM64_REG_X16,
    'x17': reg.UC_ARM64_REG_X17,
    'x18': reg.UC_ARM64_REG_X18,
    'x19': reg.UC_ARM64_REG_X19,
    'x20': reg.UC_ARM64_REG_X20,
    'x21': reg.UC_ARM64_REG_X21,
    'x22': reg.UC_ARM64_REG_X22,
    'x23': reg.UC_ARM64_REG_X23,
    'x24': reg.UC_ARM64_REG_X24,
    'x25': reg.UC_ARM64_REG_X25,
    'x26': reg.UC_ARM64_REG_X26,
    'x27': reg.UC_ARM64_REG_X27,
    'x28': reg.UC_ARM64_REG_X28,
    'x29': reg.UC_ARM64_REG_X29,
    'x30': reg.UC_ARM64_REG_X30,
    'sp': reg.UC_ARM64_REG_SP,
    'pc': reg.UC_ARM64_REG_PC,
    'nzcv': reg.UC_ARM64_REG_NZCV,

}


# A section's bytes, in the hex form the heap already uses for its contents.
def read_section(read_memory, section):
    return bytes(read_memory(section.address, section.size)).hex()


def written_in(accesses, section):
    return any(
        access['kind'] == 'write'
        and access['address'] < section.address + section.size
        and section.address < access['address'] + access['size']
        for access in accesses
    )


def create_emulator(program):
    """A fresh CPU with the program's sections, the stack and the heap mapped.

    A linked program also gets the C code it is part of, with its call stub
    pointing at the student's function, and a page of ret instructions at the
    library addresses: the C code's calls land there, a hook performs the
    call, and the ret returns to the caller.
    """
    cpu_emulator = Uc(UC_ARCH_ARM64, UC_MODE_ARM)
    cpu_emulator.reg_write(reg.UC_ARM64_REG_NZCV, 0)

    permissions = {
        '.text': UC_PROT_READ | UC_PROT_EXEC,
        '.data': UC_PROT_READ | UC_PROT_WRITE,
        '.rodata': UC_PROT_READ,
        '.bss': UC_PROT_READ | UC_PROT_WRITE,
    }
    for section in all_sections(program):
        if section.size:
            cpu_emulator.mem_map(section.address, page_size(section.size), permissions[section.name])
            if section.data:
                cpu_emulator.mem_write(section.address, section.data)

    cpu_emulator.mem_map(STACK_START, STACK_END - STACK_START, UC_PROT_READ | UC_PROT_WRITE)
    cpu_emulator.reg_write(reg.UC_ARM64_REG_SP, STACK_END)
    heap_start, heap_size = heap_layout(program)
    cpu_emulator.mem_map(heap_start, heap_size, UC_PROT_READ | UC_PROT_WRITE)

    harness = getattr(program, 'harness', None)
    if harness is not None:
        cpu_emulator.mem_write(harness.stub, linker.branch(harness.stub, harness.target))
        cpu_emulator.mem_map(LIBRARY_START, page_size(LIBRARY_END - LIBRARY_START),
                             UC_PROT_READ | UC_PROT_EXEC)
        cpu_emulator.mem_write(LIBRARY_START, RET * len(LIBRARY_SYMBOLS))
    return cpu_emulator


def library_regions(program):
    """(start, end, writable) for every range a library call may touch."""
    heap_start, heap_size = heap_layout(program)
    return (
        [(section.address, section.address + section.size, section.name in ('.data', '.bss'))
         for section in all_sections(program) if section.size]
        + [(STACK_START, STACK_END, True), (heap_start, heap_start + heap_size, True)]
    )


def entry_point(program):
    """main, as a C program starts, wherever it sits; else the first instruction."""
    instructions = program.instructions
    if program.symbols.get('main') in instructions:
        return program.symbols['main']
    return min(instructions, default=TEXT_START)


def perform_library_call(cpu_emulator, name, heap, stdio, argument, memory, context):
    """Perform one simulated library call, leaving its result in x0."""
    first = cpu_emulator.reg_read(reg.UC_ARM64_REG_X0)
    if name == 'malloc':
        cpu_emulator.reg_write(reg.UC_ARM64_REG_X0, heap.malloc(first))
    elif name == 'calloc':
        count, size = first, argument(1)
        total = count * size
        address = heap.malloc(total) if total < heap.size else 0
        if address:
            # The bytes are zero and count as written, as calloc's contract says.
            memory.write(address, bytes(total))
            heap.initialize(address)
        cpu_emulator.reg_write(reg.UC_ARM64_REG_X0, address)
    elif name == 'memset':
        count = argument(2)
        memory.validate(first, count, 'write')
        memory.write(first, bytes([argument(1) & 255]) * count)
    elif name == 'free':
        heap.free(first)
    elif name == 'labs':
        cpu_emulator.reg_write(reg.UC_ARM64_REG_X0, labs(first))
    elif name == 'isspace':
        cpu_emulator.reg_write(reg.UC_ARM64_REG_X0, isspace(first))
    elif name == 'exit':
        raise ProgramExit(first & 0xFFFFFFFF)
    elif name == 'clock':
        # The processor time this run has used, in microseconds: Linux's
        # CLOCKS_PER_SEC is 1000000.
        cpu_emulator.reg_write(reg.UC_ARM64_REG_X0, int(time.process_time() * 1_000_000))
    else:
        result = stdio.call(name, argument, memory, context)
        if name in ('fgets', 'getchar', 'scanf'):
            stdio.prompt_start = len(stdio.output)
        cpu_emulator.reg_write(reg.UC_ARM64_REG_X0, result)


def call_library(cpu_emulator, name, heap, stdio, argument, memory, context):
    """Perform one simulated library call and return to the instruction after it."""
    perform_library_call(cpu_emulator, name, heap, stdio, argument, memory, context)
    pc = context['address']
    cpu_emulator.reg_write(reg.UC_ARM64_REG_X30, pc + 4)
    cpu_emulator.reg_write(reg.UC_ARM64_REG_PC, pc + 4)


def bl_target(pc, instruction):
    """The destination of a BL, whose low 26 bits are a word-scaled offset."""
    displacement = (instruction & 0x03FFFFFF) - (instruction & 0x02000000) * 2
    return pc + displacement * 4


def run_program(program, input_events=None, execution_limit=10_000):
    cpu_emulator = create_emulator(program)

    address_to_labels = {}
    for label, address in program.symbols.items():
        if address in program.instructions:
            address_to_labels.setdefault(address, []).append(label)
    data_sections = [
        section for section in program.sections
        if section.name != '.text' and section.size
    ]
    heap_start, heap_size = heap_layout(program)
    return record_register_states(
        cpu_emulator, program.instructions, address_to_labels, program.symbols, data_sections,
        input_events or [], execution_limit, library_regions(program),
        memory_region_names(program), heap=Heap(heap_start, heap_size),
        harness=getattr(program, 'harness', None),
    )


# The stack is tracked as a sorted list of non-overlapping cells
# {'address', 'size', 'written'}. A blank cell (written == False) is
# reserved space that nothing has been stored into yet.

# Add a written cell, splitting any cells the write overlaps
def record_stack_write(stack_cells, address, size):
    end = address + size
    updated_cells = []
    for cell in stack_cells:
        cell_end = cell['address'] + cell['size']
        if cell_end <= address or cell['address'] >= end:
            updated_cells.append(cell)
            continue
        # Keep the parts of the old cell that lie outside the write
        if cell['address'] < address:
            updated_cells.append({'address': cell['address'], 'size': address - cell['address'], 'written': cell['written']})
        if cell_end > end:
            updated_cells.append({'address': end, 'size': cell_end - end, 'written': cell['written']})
    updated_cells.append({'address': address, 'size': size, 'written': True})
    return sorted(updated_cells, key=lambda cell: cell['address'])

# sp moved down: the newly reserved space becomes a blank cell,
# except where something has already been written
def reserve_stack(stack_cells, new_sp, old_sp):
    high = min(old_sp, STACK_END)
    cursor = max(new_sp, STACK_START)
    blank_cells = []
    for cell in stack_cells:
        cell_end = cell['address'] + cell['size']
        if cell_end <= cursor or cell['address'] >= high:
            continue
        if cell['address'] > cursor:
            blank_cells.append({'address': cursor, 'size': cell['address'] - cursor, 'written': False})
        cursor = cell_end
    if cursor < high:
        blank_cells.append({'address': cursor, 'size': high - cursor, 'written': False})
    return sorted(stack_cells + blank_cells, key=lambda cell: cell['address'])

# sp moved up: everything below it is released
def release_stack(stack_cells, new_sp):
    kept_cells = []
    for cell in stack_cells:
        cell_end = cell['address'] + cell['size']
        if cell_end <= new_sp:
            continue
        if cell['address'] < new_sp:
            cell = {'address': new_sp, 'size': cell_end - new_sp, 'written': cell['written']}
        kept_cells.append(cell)
    return kept_cells

# Unicorn reports a store of a 128-bit q register as two 8-byte writes.
# Detect instructions that store whole q registers so the halves can be rejoined.
def stores_q_registers(instruction):
    if (instruction >> 26) & 1 == 0:  # not a SIMD&FP load/store
        return False
    group = (instruction >> 27) & 0b111
    if group == 0b111 and (instruction >> 25) & 1 == 0:
        # STR/STUR (SIMD&FP): size == 00, opc == 10
        return (instruction >> 30) == 0b00 and ((instruction >> 22) & 0b11) == 0b10
    if group == 0b101 and (instruction >> 25) & 1 == 0:
        # STP/STNP (SIMD&FP): opc == 10, L == 0
        return (instruction >> 30) == 0b10 and ((instruction >> 22) & 1) == 0
    # ST1 (multiple structures) with Q == 1: one to four whole registers
    return ((instruction >> 30) == 0b01 and ((instruction >> 24) & 0b111111) == 0b001100
            and ((instruction >> 22) & 1) == 0 and ((instruction >> 12) & 0b1111) in (0b0111, 0b1010, 0b0110, 0b0010))

def join_q_register_halves(stack_writes):
    halves = list(zip(stack_writes[0::2], stack_writes[1::2]))
    if len(stack_writes) % 2 or not all(low[1] == 8 and high == (low[0] + 8, 8) for low, high in halves):
        return stack_writes
    return [(low[0], 16) for low, _ in halves]

# Apply one executed instruction's stack writes and sp change to the cells
def update_stack_cells(stack_cells, stack_writes, instruction, old_sp, new_sp):
    if stores_q_registers(instruction):
        stack_writes = join_q_register_halves(stack_writes)
    for address, size in stack_writes:
        stack_cells = record_stack_write(stack_cells, address, size)
    if new_sp > old_sp:
        stack_cells = release_stack(stack_cells, new_sp)
    elif new_sp < old_sp:
        stack_cells = reserve_stack(stack_cells, new_sp, old_sp)
    return stack_cells

# Get the cells between sp and the top of the stack. Written cells hold the
# value currently in memory; blank cells have no value.
def read_stack(cpu_emulator, stack_cells, sp):
    stack_snapshot = []

    for cell in stack_cells:
        start = max(cell['address'], sp)
        end = cell['address'] + cell['size']

        if start >= end:
            continue

        if cell['written']:
            value = int.from_bytes(
                cpu_emulator.mem_read(start, end - start),
                byteorder="little",
            )

            stack_snapshot.append({
                'address': start,
                'size': end - start,
                'value': value,
            })
        else:
            # Show unwritten memory in slots of at most 8 bytes.
            cursor = start

            while cursor < end:
                next_boundary = ((cursor // 8) + 1) * 8
                slot_end = min(next_boundary, end)

                stack_snapshot.append({
                    'address': cursor,
                    'size': slot_end - cursor,
                    'value': None,
                })

                cursor = slot_end

    return stack_snapshot


def read_all_registers_and_write_to_list(cpu_emulator):
    regs = []
    for i in range(31):
        register = (registers[f'x{i}'])
        regs.append(cpu_emulator.reg_read(register))
    regs.append(cpu_emulator.reg_read(reg.UC_ARM64_REG_SP))
    regs.append(cpu_emulator.reg_read(reg.UC_ARM64_REG_PC))
    regs.append(cpu_emulator.reg_read(reg.UC_ARM64_REG_NZCV))
    return regs



def signed32(value):
    value &= 0xFFFFFFFF
    return value - (1 << 32) if value >> 31 else value


def record_register_states(
    cpu_emulator,
    instructions,
    address_to_labels,
    symbols,
    data_sections,
    input_events,
    execution_limit,
    memory_regions,
    region_names=(),
    *,
    heap=None,
    harness=None,
):
    """Run the program one instruction at a time, recording every state.

    With a `harness` the program is one function of a larger C program
    (linker.py). The C code runs unrecorded wherever it is in control: from
    main to the first call of the student's function, and from each of its
    returns to the next call. That stretch is folded into the step that
    returned, so the student's steps follow one another as they do when gdb
    steps through their file. A run still going when the trace is full
    finishes unrecorded, in one last step, so its output is complete.
    """
    register_states = []
    pointer_states = [[SP_INDEX, PC_INDEX]]
    parsed_instructions = {pc: parse_instruction(statement.text) for pc, statement in instructions.items()}
    executed_addresses = []
    instruction_number = [None]
    stack_states = []
    stack_cells = []
    stack_writes = []
    memory_accesses = [[]]
    step_accesses = []
    heap = heap if heap is not None else Heap()
    heap_states = [[]]
    library_calls = {}
    stdio = Stdio(input_events)
    stdout_states = [0]
    status = None
    linked = harness is not None
    # Steps after which the C code ran: step index -> what happened.
    folded = {}
    # True while the C code runs: its memory accesses are not the step's own.
    unrecorded = [False]
    # Sections follow the heap's bookkeeping: each step names the version of
    # every section, and a version is only added when its bytes change.
    section_versions = []
    section_ids = {}
    for section in data_sections:
        section_versions.append(read_section(cpu_emulator.mem_read, section))
        section_ids[section.name] = len(section_versions) - 1
    section_states = [dict(section_ids)]
    writable_sections = [section for section in data_sections if section.name != '.rodata']

    def record_write(uc, access, address, size, value, user_data):
        stack_writes.append((address, size))

    def record_access(uc, access, address, size, value, user_data):
        kind = 'write' if access == UC_MEM_WRITE else 'read'
        heap.record_access(address, size, kind)
        if not unrecorded[0]:
            step_accesses.append({
                'kind': kind,
                'address': address,
                'size': size,
            })

    def add_stack_hook():
        return cpu_emulator.hook_add(
            UC_HOOK_MEM_WRITE,
            record_write,
            begin=STACK_START,
            end=STACK_END - 1,
        )

    def add_access_hook():
        return cpu_emulator.hook_add(
            UC_HOOK_MEM_READ | UC_HOOK_MEM_WRITE,
            record_access,
        )

    stack_hook = [add_stack_hook()]
    access_hook = [add_access_hook()]

    # An access Unicorn refuses never reaches the hook above, and UcError
    # carries no address, so capture it here purely to describe the fault.
    # Returning False leaves the error to propagate exactly as before.
    fault = {}

    def record_fault(uc, access, address, size, value, user_data):
        fault.update(address=address, size=size, kind=FAULT_KINDS.get(access, 'fetch'))
        return False

    cpu_emulator.hook_add(UC_HOOK_MEM_INVALID, record_fault)

    def record_library_access(kind, address, size):
        access = UC_MEM_WRITE if kind == 'write' else None
        record_access(cpu_emulator, access, address, size, 0, None)
        if kind == 'write' and STACK_START <= address < STACK_END:
            record_write(cpu_emulator, access, address, size, 0, None)

    library_memory = LibraryMemory(cpu_emulator, heap, memory_regions, record_library_access)

    def library_argument(index):
        if index < 8:
            return cpu_emulator.reg_read(registers[f'x{index}'])
        sp = cpu_emulator.reg_read(reg.UC_ARM64_REG_SP)
        return int.from_bytes(library_memory.read(sp + (index - 8) * 8, 8), 'little')

    counter = 0
    instruction_indices = {pc: index for index, pc in enumerate(sorted(instructions), start=1)}
    if linked:
        # A linked program starts in the C code's main.
        PC = harness.entry
    else:
        # A program with main starts there, as a C program does, wherever main
        # sits in .text. Without one, execution starts at the first instruction.
        PC = symbols['main'] if symbols.get('main') in instructions else next(iter(instruction_indices), TEXT_START)
    stopping_address = max(instructions, default=TEXT_START) + 4

    cpu_emulator.reg_write(reg.UC_ARM64_REG_PC, PC)
    initial_sp = cpu_emulator.reg_read(reg.UC_ARM64_REG_SP)
    # The return address the first function was entered with. A ret to it from
    # that function hands control back to the system: the program is done.
    exit_address = cpu_emulator.reg_read(reg.UC_ARM64_REG_X30)
    returned = None

    # The initial function exists before any call instruction executes.
    entry_labels = address_to_labels.get(PC, [])
    active_frames = [{
        'id': 0,
        'name': 'main' if linked else (entry_labels[0] if entry_labels else 'entry'),
        'entry_sp': initial_sp,
        'return_address': None,
    }]
    next_frame_id = 1

    # A caller's stack space ends where its callee entered, so every frame but
    # the innermost is fixed once the next call is made. Those snapshots are
    # built once and shared across steps; only the innermost is rebuilt.
    settled_frames = []

    def settle_frame(callee_entry_sp):
        frame = active_frames[-1]
        settled_frames.append(
            dict(frame, stack_start=callee_entry_sp, stack_end=frame['entry_sp']))

    def snapshot_frames(current_sp):
        frame = active_frames[-1]
        innermost = dict(frame, stack_start=current_sp, stack_end=frame['entry_sp'])
        return settled_frames[:len(active_frames) - 1] + [innermost]

    # Linked programs ---------------------------------------------------------

    # The registers as the student's function found them, and the callee-saved
    # ones its last return did not restore, for the message if the run fails.
    entry_state = []
    clobbered = []
    harness_calls = [0]
    function_calls = [0]
    code_start = min(instructions, default=TEXT_START)
    code_end = max(instructions, default=TEXT_START) + 4
    pointer_ranges = [(start, end) for start, end, _ in memory_regions]

    def on_harness_call(uc, address, size, user_data):
        name = LIBRARY_TARGETS[address]
        context = {
            'function': name, 'line': None, 'address': address, 'step': counter,
            'occurrence': f'c{harness_calls[0]}:{name}',
        }
        harness_calls[0] += 1
        perform_library_call(uc, name, heap, stdio, library_argument, library_memory, context)

    def on_function_call(uc, address, size, user_data):
        function_calls[0] += 1

    if linked:
        cpu_emulator.hook_add(UC_HOOK_CODE, on_harness_call, begin=LIBRARY_START, end=LIBRARY_END - 1)
        cpu_emulator.hook_add(UC_HOOK_CODE, on_function_call, begin=harness.stub, end=harness.stub)

    def run_watched(start, until):
        """emu_start, stopped early if the student's function stops being called.

        fib.c calls BigInt_add many times a second, so a second without a new
        call means a call that never returns. A watchdog stops the CPU then,
        rather than after the whole time limit. A stopped run is never resumed:
        Unicorn's pc after a stop can be the start of the block it was in.
        """
        done = threading.Event()

        def watch():
            deadline = time.monotonic() + HARNESS_TIMEOUT_SECONDS
            calls, progress = function_calls[0], time.monotonic()
            while not done.wait(0.05):
                now = time.monotonic()
                if function_calls[0] != calls:
                    calls, progress = function_calls[0], now
                elif now - progress > STUCK_SECONDS or now > deadline:
                    cpu_emulator.emu_stop()
                    return

        watchdog = threading.Thread(target=watch, daemon=True)
        watchdog.start()
        try:
            cpu_emulator.emu_start(start, until)
        finally:
            done.set()
            watchdog.join()

    def run_unrecorded(start, until, *, stack=True):
        """Run from `start` without recording until `until`, or the program ends.

        Returns main's int result, or the status passed to exit, if the
        program ended; None if it stopped at `until`. Raises what a step would
        raise, and HarnessTimeout if it ran out of time. With stack=False this
        is the unrecorded rest of a run, and the stack is not tracked either.
        """
        unrecorded[0] = True
        cpu_emulator.hook_del(access_hook[0])
        if not stack:
            cpu_emulator.hook_del(stack_hook[0])
        try:
            if stack:
                cpu_emulator.emu_start(start, until, timeout=HARNESS_TIMEOUT_SECONDS * 1_000_000)
            else:
                run_watched(start, until)
        except ProgramExit as exited:
            return signed32(exited.status)
        except UcError as error:
            if error.errno == FETCH_UNMAPPED and cpu_emulator.reg_read(reg.UC_ARM64_REG_PC) == exit_address:
                return signed32(cpu_emulator.reg_read(reg.UC_ARM64_REG_X0))
            raise
        finally:
            # Unicorn translates the block at `until` with a check that stops
            # there, and caches it: the next single step from that address
            # would stop again before executing anything. Drop the cached
            # translations of the student's code so each step executes.
            cpu_emulator.ctl_remove_cache(code_start, code_end)
            unrecorded[0] = False
            access_hook[0] = add_access_hook()
            if not stack:
                stack_hook[0] = add_stack_hook()
            # The C code's own stores bypassed the heap's bookkeeping.
            heap.mark_dirty()
        pc = cpu_emulator.reg_read(reg.UC_ARM64_REG_PC)
        if pc == exit_address:
            return signed32(cpu_emulator.reg_read(reg.UC_ARM64_REG_X0))
        if pc != until:
            raise HarnessTimeout()
        return None

    def enter_function():
        """The C code has just called the student's function."""
        nonlocal next_frame_id
        del active_frames[1:]
        del settled_frames[:]
        sp = cpu_emulator.reg_read(reg.UC_ARM64_REG_SP)
        return_address = cpu_emulator.reg_read(reg.UC_ARM64_REG_X30)
        active_frames[0]['name'] = harness.function_at(return_address)
        settle_frame(sp)
        labels = address_to_labels.get(harness.target, [])
        active_frames.append({
            'id': next_frame_id,
            'name': labels[0] if labels else f'function_{harness.target:x}',
            'entry_sp': sp,
            'return_address': return_address,
        })
        next_frame_id += 1
        entry_state[:] = read_all_registers_and_write_to_list(cpu_emulator)

    def leave_function():
        del active_frames[1:]
        del settled_frames[:]

    def guess_pointers(state):
        """After the C code ran, a register holding an address is a pointer."""
        return sorted({SP_INDEX, PC_INDEX} | {
            index for index in range(31)
            if state[index] and any(start <= state[index] < end for start, end in pointer_ranges)
        })

    def note_return():
        """The student's function is returning: note what it left changed."""
        state = read_all_registers_and_write_to_list(cpu_emulator)
        clobbered[:] = [
            'sp' if index == SP_INDEX else f'x{index}' for index in CALLEE_SAVED
            if entry_state and state[index] != entry_state[index]
        ]

    def clobber_note():
        if not clobbered:
            return None
        function = active_frames[1]['name'] if len(active_frames) > 1 else 'The function'
        names = ', '.join(clobbered[:-1]) + (' and ' if len(clobbered) > 1 else '') + clobbered[-1]
        verb = 'was' if len(clobbered) == 1 else 'were'
        return (f'When {function} last returned, {names} {verb} not what {function} was called '
                'with. Its caller relies on x19 to x29 and sp keeping their values across a call: '
                'save the ones you use on the stack in the prologue, and restore them before ret.')

    def unrecorded_failure(error, line):
        """The status for a failure while the C code (or the unrecorded rest) ran."""
        function = active_frames[1]['name'] if len(active_frames) > 1 else 'The function'
        state = read_all_registers_and_write_to_list(cpu_emulator)
        pc = state[PC_INDEX]
        if pc in instructions:
            # The rest of a run that outlasted the trace failed in the student's
            # own code: report it there, as a recorded step would.
            line = instructions[pc].line
            prefix = ''
        else:
            prefix = f'{function} returned, and then the code that called it failed: '
        if isinstance(error, HeapError):
            message = errors.render(error.parts)
            return error_status(errors.runtime_error(
                prefix + message, parts=[prefix, *error.parts] if prefix else error.parts,
                line=line, suggestion=errors.heap_suggestion(message), kind=error.kind))
        if isinstance(error, HarnessTimeout):
            return error_status(errors.runtime_error(
                f'{function} returned, and then the program ran for {HARNESS_TIMEOUT_SECONDS} '
                'seconds without finishing.', line=line, detail='harness timeout',
                suggestion=clobber_note() or (
                    f'Check that {function} returns with sp, x29 and x30 as it found them, and '
                    'that it stores only inside the objects it was given.')))
        message, parts, suggestion, detail = errors.describe_unicorn_error(error, fault, region_names)
        if prefix:
            suggestion = clobber_note() or (
                f'Check that {function} returns with sp, x29 and x30 as it found them, and that '
                'it stores only inside the objects it was given.')
            parts = [prefix, *parts] if parts else None
            message = prefix + message
        return error_status(errors.runtime_error(
            message, parts=parts, line=line, suggestion=suggestion, detail=detail))

    def run_caller(start, line):
        """Fold the C code's run from `start` into the current step.

        Returns (finished, status): `finished` is main's result if the
        program ended; `status` is set if the run cannot continue.
        """
        try:
            return run_unrecorded(start, harness.target), None
        except WaitingForInput as waiting:
            return None, {'state': 'waiting', 'pending': waiting.pending}
        except (HeapError, UcError, HarnessTimeout) as error:
            return None, unrecorded_failure(error, line)

    if linked:
        # The C code runs from main to its first call of the student's function.
        finished, status = run_caller(PC, None)
        if status is None:
            if finished is None:
                enter_function()
            else:
                returned = {'function': 'main', 'value': finished, 'step': 0}
        PC = cpu_emulator.reg_read(reg.UC_ARM64_REG_PC)
        sp = cpu_emulator.reg_read(reg.UC_ARM64_REG_SP)
        for address, size in stack_writes:
            stack_cells = record_stack_write(stack_cells, address, size)
        stack_cells = release_stack(stack_cells, sp)
        stack_writes.clear()
        stdout_states[0] = len(stdio.output)
        heap_states[0] = heap.snapshot(cpu_emulator.mem_read)
        pointer_states[0] = guess_pointers(read_all_registers_and_write_to_list(cpu_emulator))

    current_sp = cpu_emulator.reg_read(reg.UC_ARM64_REG_SP)
    frame_states = [snapshot_frames(current_sp)]

    register_states.append(
        read_all_registers_and_write_to_list(cpu_emulator)
    )
    stack_states.append(
        read_stack(cpu_emulator, stack_cells, current_sp)
    )
    executed_addresses.append(None)

    def record_step(pc, instruction, old_sp, *, link=False, library_call=None, returning=False):
        """Append the state after the instruction at `pc` to every history."""
        nonlocal stack_cells
        new_sp = cpu_emulator.reg_read(reg.UC_ARM64_REG_SP)
        stdout_states.append(len(stdio.output))
        memory_accesses.append(list(step_accesses))
        after = read_all_registers_and_write_to_list(cpu_emulator)
        register_states.append(after)
        if returning:
            pointer_states.append(guess_pointers(after))
        else:
            pointer_states.append(pointer_registers_after(
                pointer_states[-1], instruction, parsed_instructions[pc], symbols, after,
                link=link, library_call=library_call,
            ))

        stack_cells = update_stack_cells(
            stack_cells,
            stack_writes,
            instruction,
            old_sp,
            new_sp,
        )
        if returning:
            # The C code's frames below sp are gone again.
            stack_cells = release_stack(stack_cells, new_sp)
        stack_states.append(
            read_stack(cpu_emulator, stack_cells, new_sp)
        )

        heap_states.append(heap.snapshot(cpu_emulator.mem_read))

        # Re-read a section only when this step stored into it. Untouched
        # sections keep the version of the previous step.
        for section in writable_sections:
            if returning or written_in(step_accesses, section):
                contents = read_section(cpu_emulator.mem_read, section)
                if contents != section_versions[section_ids[section.name]]:
                    section_versions.append(contents)
                    section_ids[section.name] = len(section_versions) - 1
        section_states.append(dict(section_ids))
        return new_sp, after

    while (
        status is None
        and returned is None
        and counter < execution_limit
        and PC in instructions
    ):
        old_sp = cpu_emulator.reg_read(reg.UC_ARM64_REG_SP)

        instruction = int.from_bytes(
            cpu_emulator.mem_read(PC, 4),
            byteorder="little",
        )

        # Identify AArch64 call and return instructions from machine code.
        is_bl = (instruction & 0xFC000000) == 0x94000000
        is_blr = (instruction & 0xFFFFFC1F) == 0xD63F0000
        is_ret = (instruction & 0xFFFFFC1F) == 0xD65F0000

        stack_writes.clear()
        step_accesses.clear()
        fault.clear()

        library_call = None
        if is_bl:
            library_call = LIBRARY_TARGETS.get(bl_target(PC, instruction))

        try:
            if library_call:
                context = {
                    'function': library_call, 'line': instructions[PC].line,
                    'address': PC, 'step': counter,
                    'occurrence': f'{counter}:{PC:x}:{library_call}',
                }
                call_library(cpu_emulator, library_call, heap, stdio, library_argument,
                             library_memory, context)
                library_calls[PC] = library_call
            else:
                cpu_emulator.emu_start(PC, stopping_address, count=1)
        except WaitingForInput as waiting:
            status = {'state': 'waiting', 'pending': waiting.pending}
            break
        except HeapError as error:
            message = errors.render(error.parts)
            status = error_status(errors.runtime_error(
                message, parts=error.parts, line=instructions[PC].line,
                suggestion=errors.heap_suggestion(message), kind=error.kind,
            ))
            break
        except UcError as error:
            # Unicorn may try to fetch the branch destination before it
            # returns from a single step. Record the branch, then let the
            # instruction map stop execution at the destination.
            target = cpu_emulator.reg_read(reg.UC_ARM64_REG_PC)
            # A linked program has no end to fall off: a jump out of it is a fault.
            if error.errno not in (UC_ERR_FETCH_PROT, UC_ERR_FETCH_UNMAPPED) or target in instructions or linked:
                if error.errno in (UC_ERR_FETCH_PROT, UC_ERR_FETCH_UNMAPPED):
                    fault.setdefault('address', target)
                message, parts, suggestion, detail = errors.describe_unicorn_error(
                    error, fault, region_names)
                status = error_status(errors.runtime_error(
                    message, parts=parts, line=instructions[PC].line,
                    suggestion=suggestion, detail=detail,
                ))
                break

        # In a linked program, leaving the student's code returns to the C code
        # that called it, which runs until it calls the function again.
        landed = cpu_emulator.reg_read(reg.UC_ARM64_REG_PC)
        returning = linked and landed not in instructions
        if returning and not harness.text[0] <= landed < harness.text[1]:
            pointer = {'kind': 'address', 'value': str(landed)}
            parts = ['This instruction jumped to ', pointer, ', which is not an instruction of the program.']
            status = error_status(errors.runtime_error(
                errors.render(parts), parts=parts, line=instructions[PC].line,
                suggestion='A ret goes to the address in x30. If the function calls another '
                           'function, save x30 on the stack first and restore it before ret.',
                detail='jump out of program'))
            break
        if returning:
            note_return()
            finished, status = run_caller(landed, instructions[PC].line)
            if status is not None:
                break
            leave_function()
            if finished is None:
                enter_function()
                folded[counter + 1] = {'kind': 'call', 'function': active_frames[1]['name'],
                                       'return_address': landed}
            else:
                returned = {'function': 'main', 'value': finished, 'step': counter + 1}
                folded[counter + 1] = {'kind': 'finished', 'return_address': landed}

        new_sp, after = record_step(PC, instruction, old_sp, link=is_bl or is_blr,
                                    library_call=library_call, returning=returning)
        next_pc = after[PC_INDEX]

        if returning:
            pass
        elif (is_bl and not library_call) or is_blr:
            # The actual destination PC identifies the called function.
            labels = address_to_labels.get(next_pc, [])

            settle_frame(new_sp)
            active_frames.append({
                'id': next_frame_id,
                'name': labels[0] if labels else f'function_{next_pc:x}',
                'entry_sp': new_sp,
                'return_address': PC + 4,
            })
            next_frame_id += 1

        elif is_ret and len(active_frames) > 1:
            # Remove the call only if it returns to its expected caller.
            if next_pc == active_frames[-1]['return_address']:
                active_frames.pop()
                settled_frames.pop()
        elif is_ret and next_pc == exit_address and not linked:
            # main (or the first function) returned: a normal end. Its int
            # result is in w0, as the C runtime would read it.
            returned = {'function': active_frames[0]['name'],
                        'value': signed32(after[0]),
                        'step': counter + 1}

        frame_states.append(snapshot_frames(new_sp))

        executed_addresses.append(PC)
        instruction_number.append(instruction_indices[PC])
        counter += 1

        # A call that never returns would otherwise grow the trace without
        # bound: stop with a reportable error and keep every step recorded.
        if len(active_frames) > MAX_CALL_DEPTH:
            status = error_status(errors.runtime_error(
                f'The program is {MAX_CALL_DEPTH} calls deep and still has not returned.',
                line=instructions[PC].line,
                suggestion='A recursive function needs a base case that returns before '
                           'calling itself again. Check the condition that should stop it.',
                detail='call depth limit',
            ))
            break

        PC = next_pc

    if (linked and status is None and returned is None and counter >= execution_limit
            and PC in instructions):
        # The trace is full but the program is not done. Run the rest without
        # recording it, so its output is complete, and show the end state as one
        # last step. A program that never ends still stops at the limit.
        old_sp = cpu_emulator.reg_read(reg.UC_ARM64_REG_SP)
        instruction = int.from_bytes(cpu_emulator.mem_read(PC, 4), 'little')
        stack_writes.clear()
        step_accesses.clear()
        fault.clear()
        try:
            finished = run_unrecorded(PC, exit_address, stack=False)
        except HarnessTimeout:
            finished = None
        except WaitingForInput as waiting:
            finished = None
            status = {'state': 'waiting', 'pending': waiting.pending}
        except (HeapError, UcError) as error:
            finished = None
            status = unrecorded_failure(error, instructions[PC].line)
        if finished is not None:
            leave_function()
            returned = {'function': 'main', 'value': finished, 'step': counter + 1}
            folded[counter + 1] = {'kind': 'unrecorded', 'limit': execution_limit}
            stack_writes.clear()
            new_sp, _ = record_step(PC, instruction, old_sp, returning=True)
            frame_states.append(snapshot_frames(new_sp))
            executed_addresses.append(PC)
            instruction_number.append(instruction_indices[PC])
            counter += 1

    if linked and status is not None and status.get('state') == 'error' and clobber_note():
        # A failure after a return that left callee-saved registers changed is
        # most likely caused by it, wherever the failure shows up.
        info = status['error_info']
        note = clobber_note()
        if note not in (info.get('suggestion') or ''):
            info['suggestion'] = f"{note} {info['suggestion']}" if info.get('suggestion') else note

    if stdio.event_index != len(input_events):
        raise InputProtocolError('input contains submissions beyond the requested execution occurrence')
    if status is None and returned:
        status = {'state': 'completed', 'returned': returned}
    if status is None:
        status = {'state': 'execution_limit' if counter >= execution_limit and PC in instructions else 'completed'}

    return (
        register_states,
        stack_states,
        executed_addresses,
        instruction_number,
        memory_accesses,
        frame_states,
        heap_states,
        {'versions': heap.snapshots, 'chunks': heap.chunks},
        library_calls,
        pointer_states,
        section_states,
        section_versions,
        stdout_states,
        {'chunks': stdio.output, 'encoding': 'utf-8'},
        status,
        folded,
    )

# Grading ------------------------------------------------------------------

# How often the grading loop looks at the clock. Reading it every step would
# cost more than the steps; every 64 still stops a run within microseconds.
DEADLINE_CHECK_INTERVAL = 64


def signed_value(value, bits=64):
    value &= (1 << bits) - 1
    return value - (1 << bits) if value >> (bits - 1) else value


def run_for_grading(program, stdin='', execution_limit=10_000, *, counted_lines=None,
                    deadline=None, read_ranges=()):
    """Run a program to the end without recording any history.

    The visualizer's run_program snapshots every register, stack cell, frame
    and section at every step. A grader needs none of that: only how the run
    ended, its stdout, its final registers and memory, and how many
    instructions and memory accesses it took. This runs the same instruction
    loop, with the same library calls and the same fault reporting, and keeps
    counters instead of a trace.

    `stdin` is supplied up front and followed by end-of-file, so a read never
    waits. `counted_lines` limits the counts to instructions on those source
    lines (the student's, not a grader's harness); None counts every one.
    `read_ranges` is a list of (name, address, size) read after the run.
    `deadline` is a time.monotonic() value; a run still going then stops.
    """
    import time

    cpu_emulator = create_emulator(program)
    instructions = program.instructions
    region_names = memory_region_names(program)
    heap = Heap()
    stdio = Stdio([])
    stdio.input.extend(stdin.encode('utf-8'))
    stdio.eof = True

    counts = {'instructions': 0, 'memory_accesses': 0}
    counting = False

    def on_access(uc, access, address, size, value, user_data):
        heap.record_access(address, size, 'write' if access == UC_MEM_WRITE else 'read')
        if counting:
            counts['memory_accesses'] += 1

    cpu_emulator.hook_add(UC_HOOK_MEM_READ | UC_HOOK_MEM_WRITE, on_access)

    fault = {}

    def on_fault(uc, access, address, size, value, user_data):
        fault.update(address=address, size=size, kind=FAULT_KINDS.get(access, 'fetch'))
        return False

    cpu_emulator.hook_add(UC_HOOK_MEM_INVALID, on_fault)

    # Library calls touch memory through Python, which bypasses the hooks.
    # They still have to respect the heap; they are not the student's own
    # loads and stores, so they are not counted.
    library_memory = LibraryMemory(
        cpu_emulator, heap, library_regions(program),
        lambda kind, address, size: heap.record_access(address, size, kind))

    def library_argument(index):
        if index < 8:
            return cpu_emulator.reg_read(registers[f'x{index}'])
        sp = cpu_emulator.reg_read(reg.UC_ARM64_REG_SP)
        return int.from_bytes(library_memory.read(sp + (index - 8) * 8, 8), 'little')

    PC = entry_point(program)
    stopping_address = max(instructions, default=TEXT_START) + 4
    cpu_emulator.reg_write(reg.UC_ARM64_REG_PC, PC)
    exit_address = cpu_emulator.reg_read(reg.UC_ARM64_REG_X30)

    state, error, returned = None, None, None
    steps = 0
    while steps < execution_limit and PC in instructions:
        if (deadline is not None and steps % DEADLINE_CHECK_INTERVAL == 0
                and time.monotonic() > deadline):
            state = 'timeout'
            break
        instruction = int.from_bytes(cpu_emulator.mem_read(PC, 4), 'little')
        is_bl = (instruction & 0xFC000000) == 0x94000000
        is_ret = (instruction & 0xFFFFFC1F) == 0xD65F0000
        library_call = LIBRARY_TARGETS.get(bl_target(PC, instruction)) if is_bl else None
        line = instructions[PC].line
        counting = counted_lines is None or line in counted_lines
        fault.clear()

        try:
            if library_call:
                context = {
                    'function': library_call, 'line': line, 'address': PC, 'step': steps,
                    'occurrence': f'{steps}:{PC:x}:{library_call}',
                }
                call_library(cpu_emulator, library_call, heap, stdio, library_argument,
                             library_memory, context)
            else:
                cpu_emulator.emu_start(PC, stopping_address, count=1)
        except HeapError as failure:
            message = errors.render(failure.parts)
            error = errors.runtime_error(
                message, parts=failure.parts, line=line,
                suggestion=errors.heap_suggestion(message), kind=failure.kind)
            break
        except UcError as failure:
            # As in run_program: a branch out of the program can make Unicorn
            # fetch its destination before the single step returns.
            target = cpu_emulator.reg_read(reg.UC_ARM64_REG_PC)
            fetch = failure.errno in (UC_ERR_FETCH_PROT, UC_ERR_FETCH_UNMAPPED)
            if not fetch or target in instructions:
                if fetch:
                    fault.setdefault('address', target)
                message, parts, suggestion, detail = errors.describe_unicorn_error(
                    failure, fault, region_names)
                error = errors.runtime_error(
                    message, parts=parts, line=line, suggestion=suggestion, detail=detail)
                break

        steps += 1
        if counting:
            counts['instructions'] += 1
        next_pc = cpu_emulator.reg_read(reg.UC_ARM64_REG_PC)
        if is_ret and next_pc == exit_address:
            returned = {'value': signed_value(cpu_emulator.reg_read(reg.UC_ARM64_REG_X0), 32)}
            break
        PC = next_pc

    if error is not None:
        state = 'error'
    elif state is None:
        if returned:
            state = 'returned'
        elif steps >= execution_limit and PC in instructions:
            state = 'execution_limit'
        else:
            state = 'completed'

    memory = {}
    for name, address, size in read_ranges:
        try:
            memory[name] = bytes(cpu_emulator.mem_read(address, size))
        except UcError:
            memory[name] = None
    return {
        'state': state,
        'error': error,
        'returned': returned,
        'registers': read_all_registers_and_write_to_list(cpu_emulator),
        'stdout': b''.join(bytes.fromhex(chunk) for chunk in stdio.output),
        'memory': memory,
        'steps': steps,
        **counts,
    }


def main():
    assem = """mov x1, #3
    mov x2, #0
    loop:
        add x2, x2, x1
        subs x1, x1, #1
        b.ne loop
    cmp x2, #6
    b.ne else_case
    mov x3, #100
    b end_if
    else_case:
        mov x3, #200
    end_if:
        add x4, x3, #7
    """
    print(run_program(assemble_program(assem)))

if __name__ == '__main__':
    main()

