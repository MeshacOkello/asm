"""Link a program that is one module of a larger C program with the rest of it.

A COS 217 assignment can ask for one function in assembly, built together with
C files the course provides: Assignment 5's BigInt_add is linked with fib.c
and bigint.c. Such a program has no main of its own. On armlab gcc217 links it;
here this module does, so the program runs exactly as it would there.

The C side is compiled ahead of time to harness/fib.s (see build_harness.py)
and assembled once, at addresses of its own, well away from the student's
sections. Its call to the student's function goes through a one-instruction
stub, patched at load time to branch to wherever that function was placed.

The simulator records only the student's instructions. The C code runs at full
speed between them, as a library call does, so a trace shows the student's
function being called, and returning, the way a debugger stepping through
their file would.
"""
from dataclasses import dataclass, replace
from functools import lru_cache
from pathlib import Path

from assembler import Program, assemble_program
from heap import LIBRARY_SYMBOLS

HARNESS_DIR = Path(__file__).parent / 'harness'

TEXT_START = 0x500000
DATA_START = 0x510000
TEXT_END = DATA_START
# A struct BigInt is 262152 bytes and fib.c keeps three alive at once.
HEAP_START = 0x1000000
HEAP_SIZE = 0x200000


@dataclass(frozen=True)
class Harness:
    program: Program
    # Where the C code starts (its main), and the stub it calls the
    # student's function through.
    entry: int
    stub: int
    # The student's function the stub branches to.
    target: int
    heap_start: int = HEAP_START
    heap_size: int = HEAP_SIZE

    @property
    def text(self):
        section = self.program.sections[0]
        return section.address, section.address + section.size

    def function_at(self, address):
        """The name of the C function containing `address`, for frame labels."""
        best = None
        for name, start in self.program.symbols.items():
            if start in self.program.instructions and start <= address and not name.startswith('.'):
                if best is None or start > self.program.symbols[best]:
                    best = name
        return best or 'main'


# Each linkable module: the function the C side calls, and its source.
MODULES = {'BigInt_add': 'fib.s'}


@lru_cache(maxsize=None)
def assembled(function):
    """The C side for `function`, assembled with a stub standing in for it."""
    source = (HARNESS_DIR / MODULES[function]).read_text()
    source += f'\n\t.text\n{function}:\n\tb\t{function}\n'
    return assemble_program(
        source, text_start=TEXT_START, data_start=DATA_START, text_end=TEXT_END,
        library=LIBRARY_SYMBOLS)


def link(program):
    """The Harness `program` should run with, or None if it is a whole program.

    A program with its own main runs on its own, as a short program does. One
    without main that defines a function the course's C code calls is that
    module, and runs as part of the course's program.
    """
    if 'main' in program.symbols:
        return None
    for function in MODULES:
        target = program.symbols.get(function)
        if target is not None and target in program.instructions:
            harness = assembled(function)
            return Harness(harness, harness.symbols['main'], harness.symbols[function], target)
    return None


def branch(source, target):
    """The encoding of "b target" placed at `source`."""
    return (0x14000000 | (((target - source) >> 2) & 0x03FFFFFF)).to_bytes(4, 'little')


def attach(program):
    """`program`, linked with the C code it is part of when it is a module."""
    harness = link(program)
    return program if harness is None else replace(program, harness=harness)
