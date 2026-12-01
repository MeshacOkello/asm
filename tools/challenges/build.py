"""Generate the challenge folders and check every reference with the real grader.

    python3 tools/challenges/build.py            # every spec
    python3 tools/challenges/build.py slug ...   # only these

For each problem this writes backend/problems/<slug>/, then runs the reference
solution against every test through grader.grade, the code the backend grades
submissions with. The instruction limit is set from what the reference used:
four times its most expensive test, rounded up, at least the spec's minimum and
at most the simulator's 10,000. The starter code must fail.
"""
import importlib
import math
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / 'backend'))

import grader  # noqa: E402
import problems  # noqa: E402
from framework import SPECS, build_tests, write  # noqa: E402

MODULES = ('p1_arithmetic', 'p2_loops_bits', 'p3_arrays', 'p4_inplace', 'p5_strings',
           'p6_recursion')
HARNESS_STEPS = 60   # the grader's main runs at most this many instructions


def limit_for(spec, worst):
    limit = math.ceil((4 * worst + HARNESS_STEPS) / 500) * 500
    return min(problems.MAX_INSTRUCTIONS, max(spec.min_limit, limit))


def build(spec):
    tests = build_tests(spec)
    folder = write(spec, tests, problems.MAX_INSTRUCTIONS)
    problem = problems.load_problem(folder)
    results = grader.grade(problem, problem['reference'], problem['tests'])
    failed = [r for r in results if not r['passed']]
    if failed:
        first = failed[0]
        test = next(t for t in tests if t['id'] == first['id'])
        raise SystemExit(f'{spec.slug}: reference fails {len(failed)} tests; first '
                         f'{first["id"]} {test["input"]}: {first["kind"]} {first["message"]} '
                         f'actual={first["actual"]}')
    worst = max(r['instructions'] for r in results)
    limit = limit_for(spec, worst)
    if worst + HARNESS_STEPS > limit:
        raise SystemExit(f'{spec.slug}: reference needs {worst} instructions, over the limit')
    write(spec, tests, limit)
    problem = problems.load_problem(folder)
    results = grader.grade(problem, problem['reference'], problem['tests'])
    assert all(r['passed'] for r in results), spec.slug
    starter = grader.grade(problem, problem['starter'], problem['tests'])
    if all(r['passed'] for r in starter):
        raise SystemExit(f'{spec.slug}: the starter code passes every test')
    distinct = len({str(sorted(t['input'].items())) for t in tests})
    return {'slug': spec.slug, 'tests': len(tests), 'distinct': distinct,
            'hidden': sum(not t['visible'] for t in tests), 'worst': worst, 'limit': limit}


def main(selected):
    for module in MODULES:
        try:
            importlib.import_module(module)
        except ModuleNotFoundError as error:
            if error.name != module:
                raise
    specs = [s for s in SPECS if not selected or s.slug in selected]
    start = time.perf_counter()
    rows = [build(spec) for spec in specs]
    for row in rows:
        print(f'{row["slug"]:32} tests={row["tests"]:3} distinct={row["distinct"]:3} '
              f'worst={row["worst"]:5} limit={row["limit"]:5}')
    print(f'{len(rows)} problems, {sum(r["tests"] for r in rows)} tests, smallest suite '
          f'{min((r["tests"] for r in rows), default=0)}, '
          f'{time.perf_counter() - start:.1f}s')


if __name__ == '__main__':
    main(set(sys.argv[1:]))
