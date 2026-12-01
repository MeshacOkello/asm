"""Recursion, then functions built from helper functions they call."""
import math
from collections import deque

from framework import LMAX, LMIN, array, num, problem, s32, s64, tdiv, tmod, u64


# --- Recursion ---------------------------------------------------------------

def _power(base, exp):
    return s64(pow(base, exp, 1 << 64))


problem(
    slug='recursive-power', title='Fast Power, Recursively', difficulty='medium',
    tags=['recursion', 'stack-frames'],
    signature='long powerRecursive(long base, long exp)',
    intro='Write the function `powerRecursive`, which returns baseᵉˣᵖ **recursively**, by halving the exponent: base⁰ is 1; otherwise compute h = base^(exp / 2) with a recursive call, and return h·h, times one more `base` when `exp` is odd. Recursing on `exp - 1` instead would nest far too deep: `exp` can be 10¹⁸.',
    details='`base` is any `long` and `exp` is between 0 and 10¹⁸. The result wraps around as `mul` does: keep only the low 64 bits.',
    hint='Return base^exp (low 64 bits), recursing on exp / 2.',
    reference='''
        .equ    POWER_STACK_BYTECOUNT, 32
powerRecursive:
        cbnz    x1, powerRecurse
        mov     x0, 1           // base^0
        ret
powerRecurse:
        stp     x29, x30, [sp, -POWER_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x0, x1, [sp, 16]        // keep base and exp for after the call
        lsr     x1, x1, 1
        bl      powerRecursive          // h = base^(exp / 2)
        mul     x0, x0, x0              // h * h
        ldp     x1, x2, [sp, 16]
        tbz     x2, 0, powerEven
        mul     x0, x0, x1              // odd exp: one more factor of base
powerEven:
        ldp     x29, x30, [sp], POWER_STACK_BYTECOUNT
        ret
''',
    oracle=_power,
    edges=[
        ('two-to-ten', {'base': 2, 'exp': 10}),
        ('exponent-zero', {'base': 3, 'exp': 0}),
        ('negative-base', {'base': -2, 'exp': 3}),
        ('zero-to-zero', {'base': 0, 'exp': 0}),
        ('exponent-one', {'base': 5, 'exp': 1}),
        ('two-to-63', {'base': 2, 'exp': 63}),
        ('two-to-64', {'base': 2, 'exp': 64}),
        ('minus-one-even', {'base': -1, 'exp': 10**18}),
        ('minus-one-odd', {'base': -1, 'exp': 10**18 - 1}),
        ('huge-exponent', {'base': 3, 'exp': 10**18}),
        ('zero-base', {'base': 0, 'exp': 5}),
        ('ten-to-18', {'base': 10, 'exp': 18}),
    ],
    gen=lambda r: {'base': r.choice([num(r, -10, 10), num(r, LMIN, LMAX)]),
                   'exp': r.choice([r.randint(0, 70), num(r, 0, 10**18)])},
    mutants=[lambda base, exp: base if exp == 0 else _power(base, exp),
             lambda base, exp: _power(base, exp) if exp % 2 else _power(base, exp + 1),
             lambda base, exp: 0 if exp == 0 else _power(base, exp)],
)


def _fib_from(a, b, n):
    for _ in range(n):
        a, b = b, a + b
    return a


E50 = 1 << 50
problem(
    slug='fibonacci-from-seeds', title='Fibonacci from Any Start', difficulty='medium',
    tags=['recursion', 'stack-frames'],
    signature='long fibFrom(long a, long b, long n)',
    intro='A Fibonacci-like sequence starts from any two numbers: f(0) = a, f(1) = b, and f(n) = f(n − 1) + f(n − 2). With a = 2 and b = 1 it is the Lucas numbers 2, 1, 3, 4, 7, 11, … Write the function `fibFrom`, which returns f(n) by calling itself twice, once for f(n − 1) and once for f(n − 2), exactly as the definition reads.',
    details='`a` and `b` are between -2⁵⁰ and 2⁵⁰, and `n` is between 0 and 11. Anything your function needs after a call (such as `a`, `b`, `n` or the first result) must be kept in callee-saved registers or on the stack.',
    hint='Return f(n), with f(0) = a, f(1) = b; recurse twice.',
    reference='''
        .equ    FIB_STACK_BYTECOUNT, 48
fibFrom:
        cmp     x2, 1
        b.gt    fibRecurse
        csel    x0, x0, x1, lt          // n == 0: a, n == 1: b
        ret
fibRecurse:
        stp     x29, x30, [sp, -FIB_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        stp     x21, x22, [sp, 32]
        mov     x19, x0                 // a
        mov     x20, x1                 // b
        mov     x21, x2                 // n
        sub     x2, x21, 1
        bl      fibFrom                 // f(n - 1)
        mov     x22, x0
        mov     x0, x19
        mov     x1, x20
        sub     x2, x21, 2
        bl      fibFrom                 // f(n - 2)
        add     x0, x0, x22
        ldp     x21, x22, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], FIB_STACK_BYTECOUNT
        ret
''',
    oracle=_fib_from,
    edges=[
        ('fibonacci', {'a': 0, 'b': 1, 'n': 10}),
        ('lucas', {'a': 2, 'b': 1, 'n': 5}),
        ('n-zero', {'a': 5, 'b': 5, 'n': 0}),
        ('n-one', {'a': 5, 'b': 7, 'n': 1}),
        ('negative-seed', {'a': -3, 'b': 4, 'n': 6}),
        ('largest-n', {'a': 1, 'b': 1, 'n': 11}),
        ('large-seeds', {'a': E50, 'b': E50, 'n': 11}),
        ('negative-seeds', {'a': -E50, 'b': -1, 'n': 11}),
        ('n-two', {'a': 10, 'b': 20, 'n': 2}),
        ('zeros', {'a': 0, 'b': 0, 'n': 9}),
    ],
    gen=lambda r: {'a': num(r, -E50, E50), 'b': num(r, -E50, E50), 'n': r.randint(0, 11)},
    mutants=[lambda a, b, n: _fib_from(b, a, n), lambda a, b, n: _fib_from(a, b, n + 1),
             lambda a, b, n: (a if n == 0 else b * 2 ** (n - 1))],
)

E54 = 1 << 54


def _alternating(arr, n):
    return sum(v if i % 2 == 0 else -v for i, v in enumerate(arr[:n]))


def _alt_input(r):
    n = r.choice([r.randint(0, 8), r.randint(0, 60), 60])
    values = array(r, n, -E54, E54) if r.random() < 0.6 else array(r, n, -20, 20)
    if r.random() < 0.25:
        values += array(r, r.randint(1, 3), -99, 99)
    return {'arr': values, 'n': n}


problem(
    slug='alternating-sum', title='Alternating Sum, Recursively', difficulty='medium',
    tags=['recursion', 'arrays', 'stack-frames'],
    signature='long alternatingSum(const long *arr, long n)',
    intro='Write the function `alternatingSum`, which returns arr[0] − arr[1] + arr[2] − arr[3] + … over the first `n` elements, **recursively**: the alternating sum of no elements is 0, and otherwise it is arr[0] minus the alternating sum of the n − 1 elements that start at arr[1].',
    details='`n` is between 0 and 60. `arr` points to at least `n` elements; use only the first `n`. Each element is between -2⁵⁴ and 2⁵⁴. The recursion nests `n` calls deep, and the stack has room for about 4 KB, so keep each frame small: 32 or 48 bytes is plenty.',
    hint='Return arr[0] - arr[1] + arr[2] - ..., recursively.',
    reference='''
        .equ    ALT_STACK_BYTECOUNT, 32
alternatingSum:
        cbz     x1, altEmpty
        stp     x29, x30, [sp, -ALT_STACK_BYTECOUNT]!
        mov     x29, sp
        ldr     x2, [x0]
        str     x2, [sp, 16]            // keep arr[0] for after the call
        add     x0, x0, 8
        sub     x1, x1, 1
        bl      alternatingSum          // the rest, starting at arr[1]
        ldr     x2, [sp, 16]
        sub     x0, x2, x0              // arr[0] - rest
        ldp     x29, x30, [sp], ALT_STACK_BYTECOUNT
        ret
altEmpty:
        mov     x0, 0
        ret
''',
    oracle=_alternating,
    edges=[
        ('four', {'arr': [10, 3, 5, 1], 'n': 4}),
        ('empty', {'arr': [], 'n': 0}),
        ('single', {'arr': [7], 'n': 1}),
        ('odd-count', {'arr': [1, 2, 3], 'n': 3}),
        ('negatives', {'arr': [-4, -6], 'n': 2}),
        ('only-first-n', {'arr': [1, 1, 100], 'n': 2}),
        ('largest', {'arr': [E54, -E54] * 30, 'n': 60}),
        ('deepest-zeros', {'arr': [0] * 60, 'n': 60}),
    ],
    gen=_alt_input,
    mutants=[lambda arr, n: sum(arr[:n]), lambda arr, n: -_alternating(arr, n),
             lambda arr, n: _alternating(arr[:n][::-1], n)],
)

problem(
    slug='hanoi-moves', title='Tower of Hanoi Moves', difficulty='easy',
    tags=['recursion', 'stack-frames'],
    signature='long hanoiMoves(long n)',
    intro='To move a tower of `n` disks in the Tower of Hanoi, you move the top n − 1 disks out of the way, move the largest disk, then move the n − 1 disks back on top of it. Write the function `hanoiMoves`, which counts the moves **recursively** from that description: moving 0 disks takes 0 moves, and moving `n` takes twice the moves for n − 1, plus one.',
    details='`n` is between 0 and 63, so the count fits in a `long`.',
    hint='Return the number of moves for n disks, recursively.',
    reference='''
        .equ    HANOI_STACK_BYTECOUNT, 16
hanoiMoves:
        cbz     x0, hanoiZero           // no disks, no moves
        stp     x29, x30, [sp, -HANOI_STACK_BYTECOUNT]!
        mov     x29, sp
        sub     x0, x0, 1
        bl      hanoiMoves              // moves for n - 1 disks
        lsl     x0, x0, 1
        add     x0, x0, 1               // twice that, plus the largest disk
        ldp     x29, x30, [sp], HANOI_STACK_BYTECOUNT
hanoiZero:
        ret
''',
    oracle=lambda n: (1 << n) - 1,
    edges=[
        ('zero', {'n': 0}),
        ('one', {'n': 1}),
        ('three', {'n': 3}),
        ('ten', {'n': 10}),
        ('two', {'n': 2}),
        ('largest', {'n': 63}),
        ('past-32-bits', {'n': 32}),
        ('sixty-two', {'n': 62}),
    ],
    gen=lambda r: {'n': r.randint(0, 63)},
    mutants=[lambda n: s64(1 << n), lambda n: (1 << n) - 2 if n else 0, lambda n: s32((1 << n) - 1)],
)

problem(
    slug='lattice-paths', title='Lattice Paths', difficulty='medium',
    tags=['recursion', 'stack-frames'],
    signature='long latticePaths(long rows, long cols)',
    intro='Count the paths through a grid from the top-left corner to a point `rows` steps down and `cols` steps right, when each step goes one place down or one place right. Write the function `latticePaths` **recursively**: when `rows` or `cols` is 0 there is exactly one path (a straight line); otherwise every path starts with a step down or a step right, so the count is latticePaths(rows − 1, cols) + latticePaths(rows, cols − 1).',
    details='`rows` and `cols` are at least 0, and `rows + cols` is at most 9.',
    hint='Return the number of down/right paths, recursively.',
    reference='''
        .equ    PATHS_STACK_BYTECOUNT, 48
latticePaths:
        cbz     x0, pathsOne            // a straight line
        cbz     x1, pathsOne
        stp     x29, x30, [sp, -PATHS_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        str     x21, [sp, 32]
        mov     x19, x0                 // rows
        mov     x20, x1                 // cols
        sub     x0, x19, 1
        bl      latticePaths            // first step down
        mov     x21, x0
        mov     x0, x19
        sub     x1, x20, 1
        bl      latticePaths            // first step right
        add     x0, x0, x21
        ldr     x21, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], PATHS_STACK_BYTECOUNT
        ret
pathsOne:
        mov     x0, 1
        ret
''',
    oracle=lambda rows, cols: math.comb(rows + cols, rows),
    edges=[
        ('two-by-two', {'rows': 2, 'cols': 2}),
        ('one-by-one', {'rows': 1, 'cols': 1}),
        ('no-rows', {'rows': 0, 'cols': 5}),
        ('no-columns', {'rows': 4, 'cols': 0}),
        ('origin', {'rows': 0, 'cols': 0}),
        ('largest', {'rows': 5, 'cols': 4}),
        ('tall', {'rows': 8, 'cols': 1}),
        ('wide', {'rows': 1, 'cols': 8}),
    ],
    gen=lambda r: (lambda rows: {'rows': rows, 'cols': r.randint(0, 9 - rows)})(r.randint(0, 9)),
    mutants=[lambda rows, cols: rows * cols or 1, lambda rows, cols: math.comb(rows + cols, rows) - (rows > 0 and cols > 0),
             lambda rows, cols: 0 if rows == 0 or cols == 0 else math.comb(rows + cols, rows)],
)


def _mc91(n, nested=True):
    if n > 100:
        return n - 10
    return _mc91(_mc91(n + 11)) if nested else _mc91(n + 11, nested=False)


problem(
    slug='mccarthy-91', title='McCarthy 91', difficulty='medium',
    tags=['recursion', 'stack-frames'],
    signature='long mc91(long n)',
    intro="John McCarthy's 91 function is defined by a recursion that calls itself on its own result:\n\n```c\nlong mc91(long n) {\n    if (n > 100)\n        return n - 10;\n    return mc91(mc91(n + 11));\n}\n```\n\nWrite it in assembly, recursion and all.",
    details='`n` is between -50 and 10⁶.',
    hint='Return mc91(n), defined recursively.',
    reference='''
        .equ    MC91_STACK_BYTECOUNT, 16
mc91:
        cmp     x0, 100
        b.le    mc91Recurse
        sub     x0, x0, 10
        ret
mc91Recurse:
        stp     x29, x30, [sp, -MC91_STACK_BYTECOUNT]!
        mov     x29, sp
        add     x0, x0, 11
        bl      mc91                    // mc91(n + 11)
        bl      mc91                    // mc91(that)
        ldp     x29, x30, [sp], MC91_STACK_BYTECOUNT
        ret
''',
    oracle=_mc91,
    edges=[
        ('above-100', {'n': 150}),
        ('just-above', {'n': 101}),
        ('exactly-100', {'n': 100}),
        ('ninety-nine', {'n': 99}),
        ('zero', {'n': 0}),
        ('smallest', {'n': -50}),
        ('largest', {'n': 10**6}),
        ('one-eleven', {'n': 111}),
        ('ninety-one', {'n': 91}),
    ],
    gen=lambda r: {'n': r.choice([r.randint(-50, 120), num(r, -50, 10**6)])},
    mutants=[lambda n: _mc91(n, nested=False), lambda n: n - 10 if n >= 100 else 91, lambda n: 91],
)


def _inverse_input(r):
    while True:
        m = r.choice([num(r, 2, 10**9), r.randint(2, 60)])
        a = r.randint(1, m - 1) if m > 2 else 1
        if math.gcd(a, m) == 1:
            return {'a': a, 'm': m}


def _egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = _egcd(b, a % b)
    return g, y, x - (a // b) * y


problem(
    slug='modular-inverse', title='Modular Inverse', difficulty='hard',
    tags=['recursion', 'helper-functions', 'division'],
    signature='long modInverse(long a, long m)',
    intro="Write the function `modInverse`, which returns the `x` between 0 and m − 1 with a·x mod m = 1. Use the extended Euclidean algorithm, as a recursive helper that returns **two** values, `x` in `x0` and `y` in `x1`, with a·x + b·y = gcd(a, b): when b is 0, they are 1 and 0; otherwise call the helper on (b, a % b) to get x′ and y′, and return y′ and x′ − (a / b)·y′. The helper's `x` for (a, m) is the inverse, once moved into the range 0 to m − 1.",
    details='`m` is between 2 and 10⁹, `a` is between 1 and m − 1, and gcd(a, m) is 1, so the inverse exists. The helper\'s `x` can be negative.',
    hint='Return x in [0, m) with a*x % m == 1.',
    reference='''
// extendedGcd(a, b): x in x0 and y in x1 with a*x + b*y = gcd(a, b)
        .equ    EGCD_STACK_BYTECOUNT, 32
extendedGcd:
        cbnz    x1, egcdRecurse
        mov     x0, 1
        mov     x1, 0
        ret
egcdRecurse:
        stp     x29, x30, [sp, -EGCD_STACK_BYTECOUNT]!
        mov     x29, sp
        sdiv    x2, x0, x1              // q = a / b
        str     x2, [sp, 16]
        msub    x3, x2, x1, x0          // a % b
        mov     x0, x1
        mov     x1, x3
        bl      extendedGcd             // x', y' for (b, a % b)
        ldr     x2, [sp, 16]
        msub    x3, x2, x1, x0          // x' - q * y'
        mov     x0, x1                  // x = y'
        mov     x1, x3                  // y = x' - q * y'
        ldp     x29, x30, [sp], EGCD_STACK_BYTECOUNT
        ret

        .equ    INVERSE_STACK_BYTECOUNT, 32
modInverse:
        stp     x29, x30, [sp, -INVERSE_STACK_BYTECOUNT]!
        mov     x29, sp
        str     x1, [sp, 16]            // keep m
        bl      extendedGcd
        ldr     x1, [sp, 16]
        sdiv    x2, x0, x1
        msub    x0, x2, x1, x0          // x % m, with the sign of x
        cmp     x0, 0
        b.ge    inverseDone
        add     x0, x0, x1              // into 0 .. m - 1
inverseDone:
        ldp     x29, x30, [sp], INVERSE_STACK_BYTECOUNT
        ret
''',
    oracle=lambda a, m: pow(a, -1, m),
    edges=[
        ('three-mod-seven', {'a': 3, 'm': 7}),
        ('one', {'a': 1, 'm': 2}),
        ('composite-modulus', {'a': 7, 'm': 40}),
        ('self-inverse', {'a': 6, 'm': 7}),
        ('ten-mod-seventeen', {'a': 10, 'm': 17}),
        ('large-prime', {'a': 123456789, 'm': 1000000007}),
        ('largest', {'a': 999999999, 'm': 10**9}),
        ('neighbours', {'a': 10**9 - 2, 'm': 10**9 - 1}),
        ('power-of-two-modulus', {'a': 3, 'm': 1 << 29}),
        ('fibonacci-pair', {'a': 433494437, 'm': 701408733}),
    ],
    gen=_inverse_input,
    mutants=[lambda a, m: _egcd(a, m)[1], lambda a, m: m - pow(a, -1, m),
             lambda a, m: tmod(_egcd(a, m)[1], m)],
)


def _kth_input(r):
    n = r.choice([r.randint(1, 8), r.randint(1, 32), 32])
    pool = array(r, 3, LMIN, LMAX)
    values = [r.choice(pool) if r.random() < 0.3 else num(r, LMIN, LMAX) for _ in range(n)]
    if r.random() < 0.3:
        values = sorted(values, reverse=r.random() < 0.5)
    return {'arr': values, 'n': n, 'k': r.randrange(n)}


problem(
    slug='quickselect', title='k-th Smallest', difficulty='hard',
    tags=['recursion', 'arrays'],
    signature='long kthSmallest(long *arr, long n, long k)',
    intro="Write the function `kthSmallest`, which returns the value that would be at index `k` if the first `n` elements of `arr` were sorted into nondecreasing order: k = 0 is the smallest. Quickselect finds it without sorting everything: partition the elements around a pivot as quicksort does, then continue, recursively, only in the part that contains index `k`. A recursive call that is the last thing a function does can simply be a branch.",
    details='`n` is between 1 and 32, and `k` between 0 and n − 1. Values may repeat. You may rearrange the elements of `arr`; only the returned value is checked.',
    hint='Return the k-th smallest of arr[0..n-1] (k = 0 is the smallest).',
    reference='''
kthSmallest:
        cmp     x1, 1
        b.le    kthOne                  // one element: it is the answer
        lsr     x3, x1, 1               // the middle element is the pivot
        sub     x4, x1, 1               // last index
        ldr     x5, [x0, x3, lsl 3]
        ldr     x6, [x0, x4, lsl 3]
        str     x6, [x0, x3, lsl 3]     // move the pivot to the end
        str     x5, [x0, x4, lsl 3]
        mov     x6, 0                   // p: where the next small element goes
        mov     x7, 0                   // i
kthPartition:
        cmp     x7, x4
        b.ge    kthPlace
        ldr     x8, [x0, x7, lsl 3]
        cmp     x8, x5
        b.ge    kthNext
        ldr     x9, [x0, x6, lsl 3]     // smaller than the pivot: swap to p
        str     x8, [x0, x6, lsl 3]
        str     x9, [x0, x7, lsl 3]
        add     x6, x6, 1
kthNext:
        add     x7, x7, 1
        b       kthPartition
kthPlace:
        ldr     x9, [x0, x6, lsl 3]
        str     x5, [x0, x6, lsl 3]     // the pivot belongs at index p
        str     x9, [x0, x4, lsl 3]
        cmp     x2, x6
        b.eq    kthPivot
        b.lt    kthLeft
        add     x0, x0, x6, lsl 3
        add     x0, x0, 8               // the part after the pivot
        sub     x1, x1, x6
        sub     x1, x1, 1
        sub     x2, x2, x6
        sub     x2, x2, 1
        b       kthSmallest             // a tail call: nothing to do after it
kthLeft:
        mov     x1, x6                  // the part before the pivot
        b       kthSmallest
kthPivot:
        mov     x0, x5
        ret
kthOne:
        ldr     x0, [x0]
        ret
''',
    oracle=lambda arr, n, k: sorted(arr[:n])[k],
    edges=[
        ('median', {'arr': [7, 1, 5, 3, 9], 'n': 5, 'k': 2}),
        ('smallest', {'arr': [4, 2, 8], 'n': 3, 'k': 0}),
        ('largest', {'arr': [4, 2, 8], 'n': 3, 'k': 2}),
        ('single', {'arr': [-6], 'n': 1, 'k': 0}),
        ('repeats', {'arr': [3, 1, 3, 1, 3], 'n': 5, 'k': 3}),
        ('all-equal', {'arr': [5] * 32, 'n': 32, 'k': 31}),
        ('sorted', {'arr': list(range(32)), 'n': 32, 'k': 17}),
        ('reversed', {'arr': list(range(32, 0, -1)), 'n': 32, 'k': 0}),
        ('extremes', {'arr': [LMAX, LMIN, 0, -1], 'n': 4, 'k': 1}),
    ],
    gen=_kth_input,
    mutants=[lambda arr, n, k: sorted(arr[:n], reverse=True)[k], lambda arr, n, k: sorted(arr[:n])[max(k - 1, 0)],
             lambda arr, n, k: sorted(arr[:n], key=u64)[k]],
)


def _subset(arr, n, target, empty=True):
    sums = {0}
    for v in arr[:n]:
        sums |= {s + v for s in sums}
    if not empty and target == 0:
        return int(any(sum(arr[i] for i in range(n) if mask >> i & 1) == 0 for mask in range(1, 1 << n)))
    return int(target in sums)


def _subset_input(r):
    n = r.randint(0, 7)
    values = array(r, n, -10**6, 10**6) if r.random() < 0.5 else array(r, n, -20, 20)
    if values and r.random() < 0.5:
        chosen = [v for v in values if r.random() < 0.5]
        target = sum(chosen)
    else:
        target = num(r, -10**7, 10**7) if r.random() < 0.5 else num(r, -30, 30)
    return {'arr': values, 'n': n, 'target': target}


problem(
    slug='subset-sum', title='Subset Sum', difficulty='hard',
    tags=['recursion', 'arrays', 'stack-frames'],
    signature='int subsetSum(const long *arr, long n, long target)',
    intro='Write the function `subsetSum`, which returns 1 if some of the first `n` elements of `arr` (any selection, including none) add up to `target`, and 0 otherwise. Solve it **recursively**: with no elements left, the answer is whether `target` is 0; otherwise either the selection uses arr[0], and the other n − 1 elements must make target − arr[0], or it does not, and they must make `target`.',
    details='`n` is between 0 and 7, each element is between -10⁶ and 10⁶, and `target` is between -10⁷ and 10⁷. The empty selection sums to 0.',
    hint='Return 1 if some selection of arr[0..n-1] sums to target.',
    reference='''
        .equ    SUBSET_STACK_BYTECOUNT, 48
subsetSum:
        cbnz    x1, subsetRecurse
        cmp     x2, 0
        cset    w0, eq                  // no elements: only 0 can be made
        ret
subsetRecurse:
        stp     x29, x30, [sp, -SUBSET_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        str     x21, [sp, 32]
        mov     x19, x0                 // arr
        mov     x20, x1                 // n
        mov     x21, x2                 // target
        ldr     x3, [x19]
        add     x0, x19, 8
        sub     x1, x20, 1
        sub     x2, x21, x3
        bl      subsetSum               // use arr[0]
        cbnz    w0, subsetDone
        add     x0, x19, 8
        sub     x1, x20, 1
        mov     x2, x21
        bl      subsetSum               // skip arr[0]
subsetDone:
        ldr     x21, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], SUBSET_STACK_BYTECOUNT
        ret
''',
    oracle=_subset,
    edges=[
        ('found', {'arr': [3, 34, 4, 12, 5, 2], 'n': 6, 'target': 9}),
        ('not-found', {'arr': [3, 34, 4, 12, 5, 2], 'n': 6, 'target': 30}),
        ('empty-zero', {'arr': [], 'n': 0, 'target': 0}),
        ('empty-nonzero', {'arr': [], 'n': 0, 'target': 1}),
        ('negatives', {'arr': [-7, 3, 2], 'n': 3, 'target': -4}),
        ('zero-with-elements', {'arr': [5, 6], 'n': 2, 'target': 0}),
        ('everything', {'arr': [1, 2, 4, 8, 16, 32, 64], 'n': 7, 'target': 127}),
        ('not-contiguous', {'arr': [1, 10, 2], 'n': 3, 'target': 3}),
        ('single-element', {'arr': [10, 20, 30], 'n': 3, 'target': 20}),
    ],
    gen=_subset_input,
    mutants=[lambda arr, n, target: _subset(arr, n, target, empty=False),
             lambda arr, n, target: int(any(sum(arr[i:j]) == target for i in range(n) for j in range(i + 1, n + 1))),
             lambda arr, n, target: int(target == sum(arr[:n]) or target in arr[:n])],
)


def _flood(grid, rows, cols, row, col, color, diagonal=False, single=False, everywhere=False):
    original = grid[row * cols + col]
    if original == color:
        return
    if everywhere:
        grid[:] = [color if v == original else v for v in grid]
        return
    queue = deque([(row, col)])
    grid[row * cols + col] = color
    steps = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    if diagonal:
        steps += [(-1, -1), (-1, 1), (1, -1), (1, 1)]
    while queue and not single:
        r, c = queue.popleft()
        for dr, dc in steps:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr * cols + nc] == original:
                grid[nr * cols + nc] = color
                queue.append((nr, nc))


def _flood_input(r):
    rows = r.randint(1, 6)
    cols = r.randint(1, 36 // rows if rows > 1 else 6)
    cols = min(cols, 6)
    colors = r.randint(1, 3)
    grid = [r.randrange(colors) for _ in range(rows * cols)]
    if r.random() < 0.3:
        grid = [0] * (rows * cols)
    return {'grid': grid, 'rows': rows, 'cols': cols, 'row': r.randrange(rows),
            'col': r.randrange(cols), 'color': r.randrange(4)}


problem(
    slug='flood-fill', title='Flood Fill', difficulty='hard',
    tags=['recursion', 'arrays', 'stack-frames'],
    signature='void floodFill(long *grid, long rows, long cols, long row, long col, long color)',
    intro='`grid` holds a `rows`×`cols` picture in row-major order: the cell in row `r`, column `c` is `grid[r*cols + c]`. Write the function `floodFill`, which does what a paint program\'s bucket tool does: the cell at (`row`, `col`), and every cell connected to it through up, down, left and right neighbours holding the same original value, is set to `color`. Diagonal neighbours are not connected. Fill **recursively**: set a cell, then fill from each of its four neighbours that is inside the grid and still holds the original value. If the cell already holds `color`, nothing changes; check that first, or the recursion never ends.',
    details='`rows` and `cols` are between 1 and 6, `row` and `col` are inside the grid, and `color` is between 0 and 3. The recursion can nest up to 36 calls deep, so keep each frame small.',
    hint='Recolor the 4-connected region containing (row, col).',
    reference='''
        .equ    FILL_STACK_BYTECOUNT, 64
floodFill:
        madd    x6, x3, x2, x4          // row * cols + col
        ldr     x7, [x0, x6, lsl 3]     // the original value
        cmp     x7, x5
        b.eq    fillReturn              // already that color: nothing to do
        stp     x29, x30, [sp, -FILL_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        stp     x21, x22, [sp, 32]
        str     x23, [sp, 48]
        mov     x19, x0                 // grid    } the same for every
        mov     x20, x1                 // rows    } call of fillFrom, which
        mov     x21, x2                 // cols    } never changes x19-x23
        mov     x22, x7                 // original value
        mov     x23, x5                 // color
        mov     x0, x3
        mov     x1, x4
        bl      fillFrom
        ldr     x23, [sp, 48]
        ldp     x21, x22, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], FILL_STACK_BYTECOUNT
fillReturn:
        ret

// fillFrom(r, c): fill from cell (r, c) if it is inside and holds the original value.
        .equ    FROM_STACK_BYTECOUNT, 32
fillFrom:
        cmp     x0, x20
        b.hs    fillSkip                // r < 0 or r >= rows (unsigned compare)
        cmp     x1, x21
        b.hs    fillSkip                // c < 0 or c >= cols
        madd    x2, x0, x21, x1
        ldr     x3, [x19, x2, lsl 3]
        cmp     x3, x22
        b.ne    fillSkip
        str     x23, [x19, x2, lsl 3]   // paint it
        stp     x29, x30, [sp, -FROM_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x0, x1, [sp, 16]
        sub     x0, x0, 1
        bl      fillFrom                // up
        ldp     x0, x1, [sp, 16]
        add     x0, x0, 1
        bl      fillFrom                // down
        ldp     x0, x1, [sp, 16]
        sub     x1, x1, 1
        bl      fillFrom                // left
        ldp     x0, x1, [sp, 16]
        add     x1, x1, 1
        bl      fillFrom                // right
        ldp     x29, x30, [sp], FROM_STACK_BYTECOUNT
fillSkip:
        ret
''',
    oracle=_flood,
    memory=('grid',),
    edges=[
        ('region', {'grid': [1, 1, 0, 1, 0, 0, 1, 1, 1], 'rows': 3, 'cols': 3, 'row': 0, 'col': 0, 'color': 2}),
        ('already-that-color', {'grid': [1, 1, 1, 1], 'rows': 2, 'cols': 2, 'row': 1, 'col': 1, 'color': 1}),
        ('single-cell', {'grid': [0], 'rows': 1, 'cols': 1, 'row': 0, 'col': 0, 'color': 3}),
        ('diagonal-not-connected', {'grid': [1, 0, 0, 1], 'rows': 2, 'cols': 2, 'row': 0, 'col': 0, 'color': 2}),
        ('one-row', {'grid': [0, 0, 1, 0, 0], 'rows': 1, 'cols': 5, 'row': 0, 'col': 4, 'color': 3}),
        ('whole-grid', {'grid': [0] * 36, 'rows': 6, 'cols': 6, 'row': 2, 'col': 3, 'color': 1}),
        ('spiral', {'grid': [1, 1, 1, 1, 1, 1,
                             0, 0, 0, 0, 0, 1,
                             1, 1, 1, 1, 0, 1,
                             1, 0, 0, 1, 0, 1,
                             1, 0, 0, 0, 0, 1,
                             1, 1, 1, 1, 1, 1], 'rows': 6, 'cols': 6, 'row': 3, 'col': 1, 'color': 2}),
        ('one-column', {'grid': [2, 2, 0, 2], 'rows': 4, 'cols': 1, 'row': 0, 'col': 0, 'color': 0}),
        ('same-value-elsewhere', {'grid': [1, 0, 1], 'rows': 1, 'cols': 3, 'row': 0, 'col': 0, 'color': 3}),
    ],
    gen=_flood_input,
    mutants=[lambda *a: _flood(*a, diagonal=True), lambda *a: _flood(*a, single=True),
             lambda *a: _flood(*a, everywhere=True)],
)


def _depth(left, right, node, edges=False, left_only=False, shallow=False):
    def go(i):
        if i == -1:
            return 0
        if left_only:
            return 1 + go(left[i])
        a, b = go(left[i]), go(right[i])
        return 1 + (min(a, b) if shallow and a and b else max(a, b))
    d = go(node)
    return max(d - 1, 0) if edges else d


def _tree_input(r):
    size = r.choice([r.randint(1, 6), r.randint(1, 40), 40])
    labels = list(range(size))
    r.shuffle(labels)
    left, right = [-1] * size, [-1] * size
    chain = r.random() < 0.2
    for index in range(1, size):
        child = labels[index]
        while True:
            parent = labels[index - 1] if chain else labels[r.randrange(index)]
            side = left if r.random() < 0.5 else right
            if side[parent] == -1:
                side[parent] = child
                break
            other = right if side is left else left
            if other[parent] == -1:
                other[parent] = child
                break
    root = labels[0]
    node = r.choice([root, root, root, r.randrange(size), -1]) if r.random() < 0.9 else root
    return {'left': left, 'right': right, 'node': node}


problem(
    slug='tree-depth', title='Depth of a Binary Tree', difficulty='hard',
    tags=['recursion', 'arrays', 'stack-frames'],
    signature='long treeDepth(const long *left, const long *right, long node)',
    intro="A binary tree's nodes are numbered from 0, and two arrays hold its shape: `left[i]` and `right[i]` are the numbers of node `i`'s children, or -1 where a child is missing. Write the function `treeDepth`, which returns the depth of the subtree whose root is `node`: the number of nodes on its longest path from `node` down to a leaf. Recursively, an empty tree (`node` is -1) has depth 0, and any other has depth 1 + the larger of its two subtrees' depths.",
    details='The tree has between 1 and 40 nodes, and `left` and `right` have one element per node. `node` is -1 or the number of a node. A tree can be a single chain of 40 nodes, so the recursion can nest 40 calls deep: keep each frame small.',
    hint='Return the number of nodes on the longest path down from node.',
    reference='''
        .equ    DEPTH_STACK_BYTECOUNT, 48
treeDepth:
        cmn     x2, 1
        b.eq    depthEmpty              // node == -1
        stp     x29, x30, [sp, -DEPTH_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        stp     x21, x22, [sp, 32]
        mov     x19, x0                 // left
        mov     x20, x1                 // right
        mov     x21, x2                 // node
        ldr     x2, [x19, x21, lsl 3]
        bl      treeDepth               // depth of the left subtree
        mov     x22, x0
        mov     x0, x19
        mov     x1, x20
        ldr     x2, [x20, x21, lsl 3]
        bl      treeDepth               // depth of the right subtree
        cmp     x0, x22
        csel    x0, x0, x22, gt
        add     x0, x0, 1               // 1 + the deeper one
        ldp     x21, x22, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], DEPTH_STACK_BYTECOUNT
        ret
depthEmpty:
        mov     x0, 0
        ret
''',
    oracle=_depth,
    edges=[
        ('three-levels', {'left': [1, 3, -1, -1], 'right': [2, -1, -1, -1], 'node': 0}),
        ('single', {'left': [-1], 'right': [-1], 'node': 0}),
        ('empty', {'left': [-1, -1], 'right': [1, -1], 'node': -1}),
        ('right-chain', {'left': [-1, -1, -1], 'right': [1, 2, -1], 'node': 0}),
        ('subtree', {'left': [1, 3, -1, -1], 'right': [2, -1, -1, -1], 'node': 1}),
        ('root-not-zero', {'left': [-1, 0, -1], 'right': [-1, 2, -1], 'node': 1}),
        ('long-chain', {'left': list(range(1, 40)) + [-1], 'right': [-1] * 40, 'node': 0}),
        ('deep-right', {'left': [1, -1, -1, -1], 'right': [2, -1, 3, -1], 'node': 0}),
    ],
    gen=_tree_input,
    mutants=[lambda left, right, node: _depth(left, right, node, edges=True),
             lambda left, right, node: _depth(left, right, node, left_only=True),
             lambda left, right, node: _depth(left, right, node, shallow=True)],
)


# --- Helper functions -----------------------------------------------------------

E18 = 10**18


def _lcm_input(r):
    while True:
        g = r.choice([num(r, 1, 10**6), num(r, 1, 10**9)])
        p, q = num(r, 1, 10**9), num(r, 1, 10**9)
        if g * p * q // math.gcd(p, q) <= E18:
            return {'a': g * p, 'b': g * q}


problem(
    slug='lcm', title='Least Common Multiple', difficulty='medium',
    tags=['helper-functions', 'division', 'stack-frames'],
    signature='long lcm(long a, long b)',
    intro="Write the function `lcm`, which returns the least common multiple of `a` and `b`, the smallest positive number both divide. Write a helper function that computes gcd(a, b) with Euclid's algorithm, call it, and return a / gcd(a, b) × b. Dividing before multiplying matters: a × b itself can overflow even when the answer fits.",
    details='`a` and `b` are between 1 and 10¹⁸, and their least common multiple is at most 10¹⁸.',
    hint='Return lcm(a, b), using a gcd helper.',
    reference='''
// lcmGcd(a, b): gcd(a, b), by Euclid's algorithm. A leaf: it calls nothing.
lcmGcd:
        cbz     x1, lcmGcdDone
        udiv    x2, x0, x1
        msub    x2, x2, x1, x0
        mov     x0, x1
        mov     x1, x2
        b       lcmGcd
lcmGcdDone:
        ret

        .equ    LCM_STACK_BYTECOUNT, 32
lcm:
        stp     x29, x30, [sp, -LCM_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x0, x1, [sp, 16]        // a and b, needed after the call
        bl      lcmGcd
        ldp     x1, x2, [sp, 16]
        udiv    x1, x1, x0              // a / gcd
        mul     x0, x1, x2              // * b
        ldp     x29, x30, [sp], LCM_STACK_BYTECOUNT
        ret
''',
    oracle=lambda a, b: a * b // math.gcd(a, b),
    edges=[
        ('small', {'a': 4, 'b': 6}),
        ('coprime', {'a': 7, 'b': 5}),
        ('equal', {'a': 9, 'b': 9}),
        ('one', {'a': 1, 'b': 12}),
        ('multiple', {'a': 21, 'b': 7}),
        ('product-overflows', {'a': 10**12, 'b': 10**12}),
        ('largest', {'a': E18, 'b': E18}),
        ('large-coprime', {'a': 10**9, 'b': 10**9 - 1}),
        ('powers-of-two', {'a': 1 << 59, 'b': 1 << 40}),
    ],
    gen=_lcm_input,
    mutants=[lambda a, b: tdiv(s64(a * b), math.gcd(a, b)), lambda a, b: s64(a * b), lambda a, b: max(a, b)],
)

_PRIME = [False, False] + [all(n % d for d in range(2, math.isqrt(n) + 1)) for n in range(2, 101)]


problem(
    slug='count-primes', title='Count Primes', difficulty='medium',
    tags=['helper-functions', 'loops', 'stack-frames'],
    signature='long countPrimes(long n)',
    intro="Write the function `countPrimes`, which returns how many prime numbers are less than or equal to `n`. Write a helper function `isPrime` that tests one number, testing divisors `d` while d·d ≤ k, and call it for every number from 2 to `n`. The loop's counter and total must survive each call, so keep them in callee-saved registers (and save those first).",
    details='`n` is between 0 and 100.',
    hint='Return the number of primes <= n, using an isPrime helper.',
    reference='''
// countIsPrime(k): 1 if k >= 2 is prime, else 0. A leaf: it calls nothing.
countIsPrime:
        mov     x1, 2           // d
countPrimeLoop:
        mul     x2, x1, x1
        cmp     x2, x0
        b.gt    countPrimeYes
        udiv    x3, x0, x1
        msub    x3, x3, x1, x0
        cbz     x3, countPrimeNo
        add     x1, x1, 1
        b       countPrimeLoop
countPrimeYes:
        mov     x0, 1
        ret
countPrimeNo:
        mov     x0, 0
        ret

        .equ    COUNT_STACK_BYTECOUNT, 48
countPrimes:
        stp     x29, x30, [sp, -COUNT_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        str     x21, [sp, 32]
        mov     x19, x0         // n
        mov     x20, 2          // k
        mov     x21, 0          // primes found
countNext:
        cmp     x20, x19
        b.gt    countDone
        mov     x0, x20
        bl      countIsPrime
        add     x21, x21, x0
        add     x20, x20, 1
        b       countNext
countDone:
        mov     x0, x21
        ldr     x21, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], COUNT_STACK_BYTECOUNT
        ret
''',
    oracle=lambda n: sum(_PRIME[:n + 1]),
    edges=[
        ('ten', {'n': 10}),
        ('zero', {'n': 0}),
        ('one', {'n': 1}),
        ('two', {'n': 2}),
        ('thirty', {'n': 30}),
        ('largest', {'n': 100}),
        ('prime-limit', {'n': 97}),
        ('square', {'n': 49}),
        ('three', {'n': 3}),
    ],
    gen=lambda r: {'n': r.randint(0, 100)},
    mutants=[lambda n: sum(_PRIME[:n]), lambda n: sum(_PRIME[:n + 1]) + (n >= 1),
             lambda n: sum(1 for k in range(2, n + 1) if k == 2 or k % 2)],
)

E9 = 10**9
problem(
    slug='distance-squared', title='Squared Distance', difficulty='easy',
    tags=['helper-functions', 'arithmetic', 'stack-frames'],
    signature='long distanceSquared(long x1, long y1, long x2, long y2)',
    intro='Write the function `distanceSquared`, which returns the square of the distance between the points (x1, y1) and (x2, y2): (x2 − x1)² + (y2 − y1)². Write a helper function `square` and call it twice. Remember that the helper may change any caller-saved register, including `x1` through `x3`: whatever you still need after a call must be in a callee-saved register or on the stack.',
    details='Every coordinate is between -10⁹ and 10⁹, so the result fits in a `long`.',
    hint='Return (x2-x1)^2 + (y2-y1)^2, using a square helper.',
    reference='''
// square(v): v * v
square:
        mul     x0, x0, x0
        ret

        .equ    DISTANCE_STACK_BYTECOUNT, 32
distanceSquared:
        stp     x29, x30, [sp, -DISTANCE_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        sub     x19, x3, x1             // dy, kept across the call
        sub     x0, x2, x0              // dx
        bl      square
        mov     x20, x0                 // dx * dx
        mov     x0, x19
        bl      square
        add     x0, x0, x20
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], DISTANCE_STACK_BYTECOUNT
        ret
''',
    oracle=lambda x1, y1, x2, y2: (x2 - x1) ** 2 + (y2 - y1) ** 2,
    edges=[
        ('three-four-five', {'x1': 0, 'y1': 0, 'x2': 3, 'y2': 4}),
        ('same-point', {'x1': 5, 'y1': -5, 'x2': 5, 'y2': -5}),
        ('negative', {'x1': -1, 'y1': -1, 'x2': 2, 'y2': 3}),
        ('horizontal', {'x1': 7, 'y1': 2, 'x2': 1, 'y2': 2}),
        ('vertical', {'x1': 0, 'y1': 10, 'x2': 0, 'y2': -10}),
        ('largest', {'x1': -E9, 'y1': -E9, 'x2': E9, 'y2': E9}),
        ('past-32-bits', {'x1': 0, 'y1': 0, 'x2': 65536, 'y2': 0}),
        ('one-axis-large', {'x1': E9, 'y1': 0, 'x2': -E9, 'y2': 1}),
    ],
    gen=lambda r: {k: num(r, -E9, E9) for k in ('x1', 'y1', 'x2', 'y2')},
    mutants=[lambda x1, y1, x2, y2: s32((x2 - x1) ** 2) + s32((y2 - y1) ** 2),
             lambda x1, y1, x2, y2: (x2 - x1 + y2 - y1) ** 2,
             lambda x1, y1, x2, y2: 2 * (x2 - x1) ** 2],
)


def _digits_of(value):
    return sum(map(int, str(abs(value))))


def _signed_digits(value):
    total = 0
    while value:
        total += tmod(value, 10)
        value = tdiv(value, 10)
    return total


def _best_index(arr, n, key=_digits_of, last=False):
    best = None
    for i in range(n):
        if best is None or key(arr[i]) > key(arr[best]) or (last and key(arr[i]) == key(arr[best])):
            best = i
    return best


def _digit_sum_input(r):
    n = r.choice([r.randint(1, 6), r.randint(1, 30)])
    values = [r.choice([num(r, LMIN, LMAX), num(r, -999, 999), LMIN]) for _ in range(n)]
    if r.random() < 0.3:
        values = [r.choice([19, 91, 55, -28, 109, 1000]) for _ in range(n)]
    return {'arr': values, 'n': n}


problem(
    slug='max-digit-sum-index', title='Largest Digit Sum', difficulty='medium',
    tags=['helper-functions', 'arrays', 'stack-frames'],
    signature='long maxDigitSumIndex(const long *arr, long n)',
    intro="Write the function `maxDigitSumIndex`, which returns the index of the element among the first `n` of `arr` whose decimal digits add up to the most. The digits are those of the element's absolute value: -28 has digit sum 10. On a tie, return the smallest index. Write a helper that returns the digit sum of one number, and call it for each element.",
    details="`n` is between 1 and 30. Elements are any `long`s, including `LONG_MIN`, whose absolute value 9223372036854775808 does not fit in a `long`: as an unsigned number it does, so negate and then divide with `udiv`.",
    hint='Return the index of the element with the largest digit sum.',
    reference='''
// digitTotal(v): the sum of the decimal digits of v, read as unsigned.
digitTotal:
        mov     x1, 0
        mov     x2, 10
digitTotalLoop:
        cbz     x0, digitTotalDone
        udiv    x3, x0, x2
        msub    x4, x3, x2, x0
        add     x1, x1, x4
        mov     x0, x3
        b       digitTotalLoop
digitTotalDone:
        mov     x0, x1
        ret

        .equ    BEST_STACK_BYTECOUNT, 64
maxDigitSumIndex:
        stp     x29, x30, [sp, -BEST_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        stp     x21, x22, [sp, 32]
        str     x23, [sp, 48]
        mov     x19, x0         // arr
        mov     x20, x1         // n
        mov     x21, 0          // i
        mov     x22, -1         // best digit sum so far
        mov     x23, 0          // its index
bestNext:
        cmp     x21, x20
        b.ge    bestDone
        ldr     x0, [x19, x21, lsl 3]
        cmp     x0, 0
        cneg    x0, x0, lt      // |v|; LONG_MIN stays 2^63 as unsigned
        bl      digitTotal
        cmp     x0, x22
        b.le    bestSkip        // only a strictly larger sum wins
        mov     x22, x0
        mov     x23, x21
bestSkip:
        add     x21, x21, 1
        b       bestNext
bestDone:
        mov     x0, x23
        ldr     x23, [sp, 48]
        ldp     x21, x22, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], BEST_STACK_BYTECOUNT
        ret
''',
    oracle=_best_index,
    edges=[
        ('simple', {'arr': [12, 99, 5], 'n': 3}),
        ('negative', {'arr': [11, -28], 'n': 2}),
        ('tie-first-wins', {'arr': [19, 91, 55], 'n': 3}),
        ('single', {'arr': [0], 'n': 1}),
        ('long-min', {'arr': [999, LMIN], 'n': 2}),
        ('long-max', {'arr': [LMAX, LMIN], 'n': 2}),
        ('all-zero', {'arr': [0, 0, 0], 'n': 3}),
        ('large-value-small-sum', {'arr': [1000000, 9], 'n': 2}),
    ],
    gen=_digit_sum_input,
    mutants=[lambda arr, n: _best_index(arr, n, last=True), lambda arr, n: _best_index(arr, n, key=_signed_digits),
             lambda arr, n: _best_index(arr, n, key=lambda v: v)],
)


def _is_pal(k):
    return str(k) == str(k)[::-1]


def _pal_input(r):
    kind = r.randrange(3)
    if kind == 0:
        lo = r.randint(0, 150)
    elif kind == 1:
        half = str(r.randint(1, 99999))
        p = int(half + half[::-1][r.randint(0, 1):])
        lo = max(0, p - r.randint(0, 60))
    else:
        lo = num(r, 0, E9 - 60)
    hi = min(E9, lo + r.randint(0, 60))
    return {'lo': lo, 'hi': hi}


problem(
    slug='count-palindromes', title='Palindromic Numbers in a Range', difficulty='medium',
    tags=['helper-functions', 'loops', 'stack-frames'],
    signature='long countPalindromes(long lo, long hi)',
    intro="Write the function `countPalindromes`, which returns how many integers from `lo` to `hi`, inclusive, read the same forward and backward in decimal: 7, 33 and 12321 do, 10 does not. Write a helper that tests one number, by reversing its digits and comparing, and call it for each number in the range.",
    details='`lo` and `hi` are between 0 and 10⁹, with `lo` ≤ `hi` and `hi − lo` at most 60. Every single-digit number, including 0, is a palindrome.',
    hint='Return how many numbers in [lo, hi] are palindromes, using a helper.',
    reference='''
// isPalindromeNumber(k): 1 if k reads the same reversed, else 0.
isPalindromeNumber:
        mov     x1, x0          // what is left of k
        mov     x2, 0           // k reversed
        mov     x3, 10
palindromeDigits:
        cbz     x1, palindromeCompare
        udiv    x4, x1, x3
        msub    x5, x4, x3, x1
        madd    x2, x2, x3, x5
        mov     x1, x4
        b       palindromeDigits
palindromeCompare:
        cmp     x0, x2
        cset    x0, eq
        ret

        .equ    RANGE_STACK_BYTECOUNT, 48
countPalindromes:
        stp     x29, x30, [sp, -RANGE_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        str     x21, [sp, 32]
        mov     x19, x0         // k
        mov     x20, x1         // hi
        mov     x21, 0          // count
rangeLoop:
        cmp     x19, x20
        b.gt    rangeDone
        mov     x0, x19
        bl      isPalindromeNumber
        add     x21, x21, x0
        add     x19, x19, 1
        b       rangeLoop
rangeDone:
        mov     x0, x21
        ldr     x21, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], RANGE_STACK_BYTECOUNT
        ret
''',
    oracle=lambda lo, hi: sum(_is_pal(k) for k in range(lo, hi + 1)),
    edges=[
        ('small', {'lo': 1, 'hi': 30}),
        ('one-number', {'lo': 121, 'hi': 121}),
        ('none', {'lo': 123, 'hi': 130}),
        ('zero', {'lo': 0, 'hi': 0}),
        ('single-digits', {'lo': 0, 'hi': 9}),
        ('top', {'lo': E9 - 60, 'hi': E9}),
        ('around-a-palindrome', {'lo': 12300, 'hi': 12340}),
        ('ten-to-twenty', {'lo': 10, 'hi': 20}),
        ('ends-on-one', {'lo': 89, 'hi': 99}),
        ('starts-on-one', {'lo': 99, 'hi': 101}),
    ],
    gen=_pal_input,
    mutants=[lambda lo, hi: sum(_is_pal(k) for k in range(lo, hi)), lambda lo, hi: sum(_is_pal(k) for k in range(max(lo, 10), hi + 1)),
             lambda lo, hi: sum(_is_pal(k) for k in range(max(lo, 1), hi + 1))],
)


def _gcd_all(arr, n):
    g = 0
    for v in arr[:n]:
        g = math.gcd(g, v)
    return g


def _gcd_signed(arr, n):
    g = 0
    for v in arr[:n]:
        a, b = g, v
        while b:
            a, b = b, tmod(a, b)
        g = a
    return g


def _array_gcd_input(r):
    n = r.choice([r.randint(1, 6), r.randint(1, 100)])
    g = r.choice([1, num(r, 1, 1000), num(r, 1, 10**9)])
    values = [r.choice([-1, 1]) * g * num(r, 0, E18 // g) for _ in range(n)]
    if all(v == 0 for v in values):
        values[0] = g
    return {'arr': values, 'n': n}


problem(
    slug='array-gcd', title='GCD of an Array', difficulty='medium',
    tags=['helper-functions', 'arrays', 'division'],
    signature='long arrayGcd(const long *arr, long n)',
    intro="Write the function `arrayGcd`, which returns the greatest common divisor of the first `n` elements of `arr`: the largest positive number that divides all of them. Write a helper that returns gcd(a, b) by Euclid's algorithm, and fold it over the array: g = gcd(g, arr[i]), starting from g = 0 (gcd(0, x) is x). Signs do not matter: use absolute values.",
    details='`n` is between 1 and 100, each element is between -10¹⁸ and 10¹⁸, and at least one of them is not 0.',
    hint='Return the gcd of arr[0..n-1], using a gcd helper.',
    reference='''
// pairGcd(a, b): gcd of two non-negative numbers. A leaf: it calls nothing.
pairGcd:
        cbz     x1, pairGcdDone
        udiv    x2, x0, x1
        msub    x2, x2, x1, x0
        mov     x0, x1
        mov     x1, x2
        b       pairGcd
pairGcdDone:
        ret

        .equ    FOLD_STACK_BYTECOUNT, 48
arrayGcd:
        stp     x29, x30, [sp, -FOLD_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        str     x21, [sp, 32]
        mov     x19, x0         // next element
        mov     x20, x1         // elements left
        mov     x21, 0          // g
foldLoop:
        cbz     x20, foldDone
        ldr     x1, [x19], 8
        cmp     x1, 0
        cneg    x1, x1, lt      // |arr[i]|
        mov     x0, x21
        bl      pairGcd
        mov     x21, x0
        sub     x20, x20, 1
        b       foldLoop
foldDone:
        mov     x0, x21
        ldr     x21, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], FOLD_STACK_BYTECOUNT
        ret
''',
    oracle=_gcd_all,
    edges=[
        ('three', {'arr': [12, 18, 24], 'n': 3}),
        ('coprime', {'arr': [6, 10, 15], 'n': 3}),
        ('single', {'arr': [42], 'n': 1}),
        ('negative', {'arr': [-8, 12], 'n': 2}),
        ('with-zero', {'arr': [0, 35, 0, 14], 'n': 4}),
        ('single-negative', {'arr': [-9], 'n': 1}),
        ('large', {'arr': [E18, 5 * 10**17, 2 * 10**17], 'n': 3}),
        ('only-first-n', {'arr': [4, 8, 2], 'n': 2}),
    ],
    gen=_array_gcd_input,
    mutants=[_gcd_signed, lambda arr, n: math.gcd(arr[0], arr[1]) if n > 1 else abs(arr[0]),
             lambda arr, n: min(abs(v) for v in arr[:n] if v)],
)
