"""Reference totals: what each problem's reference solution costs, checked once.

Every accepted submission is shown next to its reference solution's totals,
and a reference that fails its own tests must stop the backend. Grading every
reference at startup proves both, but with a hundred problems it takes long
enough to time out a slow free-tier instance while it boots.

So the totals are kept in reference_totals.json, one entry per problem, each
with a fingerprint of everything that decides the result: the problem's kind,
limits, function and tests, its reference solution, the grading code and the
pinned emulator versions. At startup an entry is used only if its fingerprint
still matches; any other problem is graded then, exactly as before. Change a
test, a reference or the simulator and that problem is regraded.

    python3 reference_totals.py           grade every reference, write the file
    python3 reference_totals.py --check   fail if any entry is missing or stale

The Docker build runs the first form, so a broken reference fails the deploy
instead of the boot, and the image always ships a complete file.
"""
import hashlib
import json
import logging
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE_PATH = HERE / 'reference_totals.json'
# The backend modules grader.grade runs (its transitive imports), plus the
# pinned Keystone and Unicorn versions: a change to any of them can change a
# reference's result or its counts.
ENGINE_FILES = (
    'assembler.py', 'errors.py', 'grader.py', 'heap.py', 'instruction_parser.py',
    'library_io.py', 'linker.py', 'pointer_registers.py', 'simulator.py', 'requirements.txt',
)
VERSION = 1

logger = logging.getLogger(__name__)


def engine_fingerprint():
    digest = hashlib.sha256()
    for name in ENGINE_FILES:
        digest.update(name.encode() + b'\0' + (HERE / name).read_bytes() + b'\0')
    return digest.hexdigest()


def fingerprint(problem, engine):
    graded = {key: problem[key] for key in ('kind', 'limits', 'function', 'tests', 'reference')}
    text = json.dumps({'version': VERSION, 'engine': engine, 'problem': graded}, sort_keys=True)
    return hashlib.sha256(text.encode()).hexdigest()


def read_cache(path=CACHE_PATH):
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def cached_totals(problems, path=CACHE_PATH):
    """{slug: totals} for every problem whose cached fingerprint still matches."""
    cache = read_cache(path)
    engine = engine_fingerprint()
    totals = {}
    for slug, problem in problems.items():
        entry = cache.get(slug)
        if (isinstance(entry, dict) and entry.get('fingerprint') == fingerprint(problem, engine)
                and isinstance(entry.get('totals'), dict)):
            totals[slug] = entry['totals']
    return totals


def write_cache(problems, totals, path=CACHE_PATH):
    engine = engine_fingerprint()
    entries = {slug: {'fingerprint': fingerprint(problems[slug], engine), 'totals': totals[slug]}
               for slug in sorted(totals)}
    path.write_text(json.dumps(entries, indent=1, sort_keys=True) + '\n', encoding='utf-8')


def grade_all(problems, run):
    """Grade every reference with run(problem, source, tests); each must pass.

    Returns {slug: totals}. A reference that fails any of its tests raises
    ProblemError naming its file and the test, which stops the backend.
    """
    import problems as problem_files
    import scoring

    totals = {}
    for slug, problem in problems.items():
        results = run(problem, problem['reference'], problem['tests'])
        for result in results:
            if not result['passed']:
                raise problem_files.ProblemError(
                    f'{problem_files.PROBLEMS_DIR / slug / "reference.s"}: the reference '
                    f'solution fails test "{result["id"]}" ({result["kind"]}: {result["message"]})')
        totals[slug] = scoring.totals(results)
    return totals


def load_or_grade(problems, run, path=CACHE_PATH):
    """Totals for every problem: cached where current, graded with `run` otherwise."""
    totals = cached_totals(problems, path)
    stale = {slug: problem for slug, problem in problems.items() if slug not in totals}
    if stale:
        logger.warning('Grading %d of %d reference solutions whose cached totals are missing '
                       'or stale (run python3 backend/reference_totals.py to refresh them).',
                       len(stale), len(problems))
        totals.update(grade_all(stale, run))
    return totals


def main(argv):
    sys.path.insert(0, str(HERE))
    import grader
    import problems as problem_files

    loaded = problem_files.load_problems()
    if '--check' in argv:
        stale = sorted(set(loaded) - set(cached_totals(loaded)))
        if stale:
            print(f'{len(stale)} of {len(loaded)} reference totals are missing or stale: '
                  f'{", ".join(stale)}. Run python3 backend/reference_totals.py.')
            return 1
        print(f'All {len(loaded)} reference totals are current.')
        return 0

    # A build step, not the server: grade in this process, with the grader the
    # worker runs. Every reference is graded, whatever the file says.
    totals = grade_all(loaded, grader.grade)
    write_cache(loaded, totals)
    tests = sum(len(problem['tests']) for problem in loaded.values())
    print(f'Graded {len(totals)} reference solutions against {tests} tests; '
          f'all passed. Wrote {CACHE_PATH.name}.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
