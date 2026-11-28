"""Compile harness/fib.c to harness/fib.s, the C side a BigInt_add is linked with.

Run this after changing fib.c:

    python3 backend/harness/build_harness.py

It needs a clang that can target aarch64-linux-gnu (Apple's clang can). The
generated file is committed, so the backend itself never needs a compiler.

The flags match what the course's gcc217 -D NDEBUG -O build produces closely
enough for a student's BigInt_add to be called the same way: an optimized
caller that keeps values in callee-saved registers across the call, and the
AAPCS64 Linux calling convention, variadic arguments in registers included.
The output is then reduced to the directives the simulator's assembler reads.
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
SOURCE = HERE / 'fib.c'
OUTPUT = HERE / 'fib.s'

FLAGS = [
    '--target=aarch64-linux-gnu', '-O1', '-S',
    # Only x registers, so the code uses no SIMD instructions.
    '-mgeneral-regs-only',
    '-fno-asynchronous-unwind-tables', '-fno-unwind-tables', '-fno-stack-protector',
    '-fno-pic', '-fno-pie', '-fno-addrsig', '-fno-ident',
    # Keep calls to the C library as calls: the simulator provides them.
    '-ffreestanding', '-fno-builtin',
]

COMMON = re.compile(r'^\s*\.comm\s+([\w.$]+)\s*,\s*(\d+)\s*(?:,\s*(\d+))?\s*$')


def clean(assembly):
    """The compiler's output, in the subset of directives the assembler accepts."""
    lines = []
    storage = []
    for line in assembly.splitlines():
        stripped = line.strip()
        directive = stripped.split(None, 1)[0] if stripped else ''
        if directive in ('.file', '.local') or '.note.GNU-stack' in stripped:
            continue
        if directive == '.section':
            name = stripped.split(None, 1)[1].split(',', 1)[0].strip().strip('"')
            # Merged string sections (.rodata.str1.1) are ordinary read-only data.
            if name.startswith('.rodata'):
                lines.append('\t.section\t.rodata')
                continue
            raise SystemExit(f'unexpected section {name!r} in the compiler output')
        common = COMMON.match(line)
        if common:
            name, size, alignment = common.groups()
            storage += [f'\t.balign\t{alignment or 1}', f'{name}:', f'\t.space\t{size}']
            continue
        lines.append(line)
    if storage:
        lines += ['', '\t.bss'] + storage
    return '\n'.join(lines) + '\n'


def main():
    clang = sys.argv[1] if len(sys.argv) > 1 else 'clang'
    result = subprocess.run([clang, *FLAGS, str(SOURCE), '-o', '-'],
                            check=True, capture_output=True, text=True)
    header = (f'// Generated from fib.c by build_harness.py. Do not edit.\n'
              f'// {clang} {" ".join(FLAGS)}\n')
    OUTPUT.write_text(header + clean(result.stdout))
    print(f'wrote {OUTPUT}')


if __name__ == '__main__':
    main()
