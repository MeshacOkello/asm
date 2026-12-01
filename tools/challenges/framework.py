"""Build challenge folders in backend/problems/ from Python specs.

Each spec names a function problem: its C signature, statement text, a
reference solution in assembly, and an oracle written in Python that computes
every expected value independently of the assembly. The tests are a problem's
hand-picked edge cases (the first five are the visible examples) followed by
deterministic random inputs, until the problem has its target number of
distinct inputs.

A spec may also list mutants: Python versions of plausible student mistakes.
The build fails if some mutant agrees with the oracle on every test, because
then the tests could not tell that mistake from a correct answer.
"""
import copy
import json
import random
import re
import zlib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[2]
PROBLEMS_DIR = ROOT / 'backend' / 'problems'

M64 = (1 << 64) - 1
LMIN, LMAX = -(1 << 63), (1 << 63) - 1
IMIN, IMAX = -(1 << 31), (1 << 31) - 1
VISIBLE = 5
MIN_HIDDEN = 45
MIN_DISTINCT = 50
DEFAULT_TOTAL = 55


def s64(value):
    value &= M64
    return value - (1 << 64) if value >> 63 else value


def u64(value):
    return value & M64


def s32(value):
    value &= 0xFFFFFFFF
    return value - (1 << 32) if value >> 31 else value


def tdiv(a, b):
    """C's division: the quotient truncated toward zero."""
    q = abs(a) // abs(b)
    return q if (a < 0) == (b < 0) else -q


def tmod(a, b):
    return a - b * tdiv(a, b)


def num(rng, lo, hi):
    """A value in [lo, hi] whose magnitude is spread over every bit length."""
    top = max(abs(lo), abs(hi)).bit_length()
    for _ in range(200):
        bits = rng.randint(0, top)
        value = rng.getrandbits(bits) if bits else 0
        if rng.random() < 0.5:
            value = -value
        if lo <= value <= hi:
            return value
    return rng.randint(lo, hi)


def array(rng, n, lo, hi):
    return [num(rng, lo, hi) for _ in range(n)]


def text(rng, n, alphabet):
    return ''.join(rng.choice(alphabet) for _ in range(n))


# ---------------------------------------------------------------------------

C_TYPES = {
    'long': 'long', 'int': 'int', 'long *': 'long[]', 'const long *': 'long[]',
    'char *': 'char*', 'const char *': 'char*',
}
SIGNATURE = re.compile(r'^(long|int|void) ([A-Za-z_]\w*)\((.*)\)$')
PARAMETER = re.compile(r'^(.*?)\s*([A-Za-z_]\w*)$')


def parse_signature(signature):
    match = SIGNATURE.match(signature)
    if not match:
        raise ValueError(f'cannot parse signature {signature!r}')
    returns, name, params = match.groups()
    args = []
    for param in filter(None, (p.strip() for p in params.split(','))):
        ctype, arg = PARAMETER.match(param).groups()
        ctype = ctype.replace(' *', ' *').strip()
        if ctype.endswith('*') and not ctype.endswith(' *'):
            ctype = ctype[:-1].rstrip() + ' *'
        args.append({'name': arg, 'type': C_TYPES[ctype]})
    return name, args, returns


@dataclass
class Spec:
    slug: str
    title: str
    difficulty: str
    tags: list
    signature: str
    intro: str
    details: str
    reference: str
    oracle: Callable
    edges: list
    gen: Callable
    memory: tuple = ()
    mutants: list = field(default_factory=list)
    hint: str = ''
    total: int = DEFAULT_TOTAL
    min_limit: int = 1000

    def __post_init__(self):
        self.name, self.args, self.returns = parse_signature(self.signature)


SPECS = []


def problem(**fields):
    spec = Spec(**fields)
    if any(existing.slug == spec.slug for existing in SPECS):
        raise ValueError(f'duplicate slug {spec.slug}')
    SPECS.append(spec)
    return spec


# ---------------------------------------------------------------------------

def key(inputs):
    return json.dumps(inputs, sort_keys=True)


def evaluate(spec, function, inputs):
    """What `function` (the oracle or a mutant) says one test expects."""
    arguments = copy.deepcopy(inputs)
    value = function(*(arguments[argument['name']] for argument in spec.args))
    expected = {}
    if spec.returns != 'void':
        if value is None:
            raise ValueError(f'{spec.slug}: oracle returned nothing for {inputs}')
        expected['x0'] = int(value)
    elif value is not None:
        raise ValueError(f'{spec.slug}: a void oracle returned {value!r}')
    if spec.memory:
        expected['memory'] = {name: list(arguments[name]) for name in spec.memory}
    return expected


def check_range(spec, inputs, expected):
    for argument in spec.args:
        value = inputs[argument['name']]
        kind = argument['type']
        if kind == 'long':
            assert LMIN <= value <= LMAX, (spec.slug, inputs)
        elif kind == 'int':
            assert IMIN <= value <= IMAX, (spec.slug, inputs)
        elif kind == 'long[]':
            assert len(value) <= 256 and all(LMIN <= v <= LMAX for v in value), (spec.slug, inputs)
        else:
            assert '\0' not in value and len(value.encode()) <= 1024, (spec.slug, inputs)
    if 'x0' in expected:
        bounds = (IMIN, IMAX) if spec.returns == 'int' else (LMIN, LMAX)
        assert bounds[0] <= expected['x0'] <= bounds[1], (spec.slug, inputs, expected)


def build_tests(spec):
    rng = random.Random(zlib.crc32(spec.slug.encode()))
    tests, seen = [], set()
    if len(spec.edges) < VISIBLE:
        raise ValueError(f'{spec.slug}: needs at least {VISIBLE} edge cases')
    for index, (test_id, inputs) in enumerate(spec.edges):
        if key(inputs) in seen:
            raise ValueError(f'{spec.slug}: edge case {test_id} repeats an earlier input')
        seen.add(key(inputs))
        tests.append({'id': test_id, 'visible': index < VISIBLE, 'input': inputs})
    attempts = 0
    number = 0
    while len(tests) < spec.total and attempts < 20000:
        attempts += 1
        inputs = spec.gen(rng)
        if key(inputs) in seen:
            continue
        seen.add(key(inputs))
        number += 1
        tests.append({'id': f'random-{number:02d}', 'visible': False, 'input': inputs})
    ids = [test['id'] for test in tests]
    assert len(set(ids)) == len(ids), spec.slug
    if len(seen) < MIN_DISTINCT or sum(not t['visible'] for t in tests) < MIN_HIDDEN:
        raise ValueError(f'{spec.slug}: only {len(seen)} distinct inputs')
    for test in tests:
        test['expected'] = evaluate(spec, spec.oracle, test['input'])
        check_range(spec, test['input'], test['expected'])
    for mutant in spec.mutants:
        caught = False
        for test in tests:
            try:
                caught = evaluate(spec, mutant, test['input']) != test['expected']
            except Exception:
                caught = True
            if caught:
                break
        if not caught:
            raise ValueError(f'{spec.slug}: no test catches mutant {spec.mutants.index(mutant)}')
    return tests


# ---------------------------------------------------------------------------

def c_string(value):
    out = []
    for byte in value.encode('utf-8'):
        char = chr(byte)
        if char == '"':
            out.append('\\"')
        elif char == '\\':
            out.append('\\\\')
        elif char == '\n':
            out.append('\\n')
        elif char == '\t':
            out.append('\\t')
        elif 32 <= byte < 127:
            out.append(char)
        else:
            out.append(f'\\x{byte:02x}')
    return '"' + ''.join(out) + '"'


def show(argument, value):
    if argument['type'] == 'long[]':
        return '[' + ', '.join(map(str, value)) + ']'
    if argument['type'] == 'char*':
        return c_string(value)
    return str(value)


def examples(spec, tests):
    rows = []
    for test in tests[:VISIBLE]:
        call = f'{spec.name}(' + ', '.join(
            show(a, test['input'][a['name']]) for a in spec.args) + ')'
        parts = []
        if 'x0' in test['expected']:
            parts.append(f'returns {test["expected"]["x0"]}')
        for name, values in test['expected'].get('memory', {}).items():
            if values != test['input'][name]:
                parts.append(f'{name} becomes [' + ', '.join(map(str, values)) + ']')
        if not parts:
            parts.append('changes nothing')
        rows.append((call, ', '.join(parts)))
    width = max(len(call) for call, _ in rows)
    return '\n'.join(f'{call.ljust(width)}  {result}' for call, result in rows)


def register_line(spec):
    names = []
    for index, argument in enumerate(spec.args):
        register = f'w{index}' if argument['type'] == 'int' else f'x{index}'
        names.append(f'`{argument["name"]}` in `{register}`')
    if not names:
        return ''
    if len(names) == 1:
        return f'{names[0][0].upper()}{names[0][1:]}'.replace(' in ', ' arrives in ', 1) + '.'
    listed = ', '.join(names[:-1]) + ' and ' + names[-1]
    return f'The arguments arrive as the calling convention places them: {listed}.'


def return_line(spec):
    if spec.returns == 'void':
        return 'The function returns nothing.'
    register = 'w0' if spec.returns == 'int' else 'x0'
    return f'Return the result in `{register}`.'


def statement(spec, tests):
    return (f'{spec.intro.strip()}\n\n```c\n{spec.signature};\n```\n\n'
            f'{register_line(spec)} {spec.details.strip()} {return_line(spec)}\n\n'
            f'## Examples\n\n```\n{examples(spec, tests)}\n```\n')


def starter(spec):
    registers = []
    for index, argument in enumerate(spec.args):
        register = f'w{index}' if argument['type'] == 'int' else f'x{index}'
        registers.append(f'{argument["name"]} in {register}')
    lines = [f'// {spec.signature}']
    if registers:
        lines.append('// ' + ', '.join(registers) + '.' + (f' {spec.hint}' if spec.hint else ''))
    elif spec.hint:
        lines.append(f'// {spec.hint}')
    lines += [
        '        .section .text',
        f'        .global {spec.name}',
        f'{spec.name}:',
        '        // Your code here',
    ]
    if spec.returns == 'long':
        lines.append('        mov     x0, 0')
    elif spec.returns == 'int':
        lines.append('        mov     w0, 0')
    lines.append('        ret')
    return '\n'.join(lines) + '\n'


def reference(spec):
    body = spec.reference.strip('\n')
    return (f'// {spec.signature}\n        .section .text\n        .global {spec.name}\n'
            f'{body}\n')


def problem_json(spec, instructions):
    function = {
        'name': spec.name, 'signature': spec.signature,
        'args': spec.args, 'returns': spec.returns,
    }
    meta = {
        'title': spec.title, 'slug': spec.slug, 'difficulty': spec.difficulty,
        'tags': spec.tags, 'kind': 'function',
        'limits': {'instructions': instructions, 'seconds': 2},
        'function': function,
    }
    return json.dumps(meta, indent=2) + '\n'


def tests_json(tests):
    return '[\n' + ',\n'.join('  ' + json.dumps(test, ensure_ascii=False) for test in tests) + '\n]\n'


def write(spec, tests, instructions):
    folder = PROBLEMS_DIR / spec.slug
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'problem.json').write_text(problem_json(spec, instructions), encoding='utf-8')
    (folder / 'statement.md').write_text(statement(spec, tests), encoding='utf-8')
    (folder / 'starter.s').write_text(starter(spec), encoding='utf-8')
    (folder / 'tests.json').write_text(tests_json(tests), encoding='utf-8')
    (folder / 'reference.s').write_text(reference(spec), encoding='utf-8')
    return folder
