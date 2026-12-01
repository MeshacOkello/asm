"""Arithmetic and comparison problems: single expressions, then branches."""
from framework import (IMAX, IMIN, LMAX, LMIN, M64, num, problem, s32, s64, tdiv, tmod,
                       u64)

E61 = 1 << 61


# --- Arithmetic --------------------------------------------------------------

problem(
    slug='add-three', title='Add Three Numbers', difficulty='easy', tags=['arithmetic'],
    signature='long addThree(long a, long b, long c)',
    intro='Write the function `addThree`, which returns the sum of its three arguments.',
    details='Each argument is between -2⁶¹ and 2⁶¹, so the sum always fits in a `long`.',
    hint='Return a + b + c.',
    reference='''
addThree:
        add     x0, x0, x1      // a + b
        add     x0, x0, x2      // (a + b) + c
        ret
''',
    oracle=lambda a, b, c: a + b + c,
    edges=[
        ('small', {'a': 1, 'b': 2, 'c': 3}),
        ('mixed-signs', {'a': 5, 'b': -12, 'c': 4}),
        ('zeros', {'a': 0, 'b': 0, 'c': 0}),
        ('trillions', {'a': 10**12, 'b': 2 * 10**12, 'c': 3 * 10**12}),
        ('all-minus-one', {'a': -1, 'b': -1, 'c': -1}),
        ('past-32-bits', {'a': (1 << 31) - 1, 'b': 1, 'c': 0}),
        ('upper-halves', {'a': 1 << 32, 'b': 1 << 32, 'c': -1}),
        ('largest-sum', {'a': E61, 'b': E61, 'c': E61}),
        ('smallest-sum', {'a': -E61, 'b': -E61, 'c': -E61}),
        ('cancel', {'a': E61, 'b': -E61, 'c': 7}),
        ('c-only', {'a': 0, 'b': 0, 'c': -99}),
    ],
    gen=lambda r: {'a': num(r, -E61, E61), 'b': num(r, -E61, E61), 'c': num(r, -E61, E61)},
    mutants=[lambda a, b, c: a + b, lambda a, b, c: s32(a + b + c), lambda a, b, c: a + b - c],
)

B31 = (1 << 31) - 1
problem(
    slug='difference-of-squares', title='Difference of Squares', difficulty='easy',
    tags=['arithmetic'],
    signature='long squareDiff(long a, long b)',
    intro='Write the function `squareDiff`, which returns a² − b².',
    details='Both arguments are between -(2³¹ − 1) and 2³¹ − 1, so each square fits in a `long`.',
    hint='Return a*a - b*b.',
    reference='''
squareDiff:
        mul     x2, x0, x0      // a * a
        msub    x0, x1, x1, x2  // a*a - b*b
        ret
''',
    oracle=lambda a, b: a * a - b * b,
    edges=[
        ('five-three', {'a': 5, 'b': 3}),
        ('three-five', {'a': 3, 'b': 5}),
        ('zeros', {'a': 0, 'b': 0}),
        ('negative-a', {'a': -7, 'b': 2}),
        ('neighbours', {'a': 100000, 'b': 99999}),
        ('largest-a', {'a': B31, 'b': 0}),
        ('largest-b', {'a': 0, 'b': B31}),
        ('opposites', {'a': -B31, 'b': B31}),
        ('square-is-2-to-32', {'a': 65536, 'b': 0}),
        ('both-large', {'a': B31, 'b': 46341}),
        ('negative-b', {'a': 1, 'b': -1000000}),
    ],
    gen=lambda r: {'a': num(r, -B31, B31), 'b': num(r, -B31, B31)},
    mutants=[lambda a, b: (a - b) ** 2, lambda a, b: s32(a * a) - s32(b * b),
             lambda a, b: b * b - a * a],
)

M6 = 10**6
problem(
    slug='quadratic-value', title='Value of a Quadratic', difficulty='easy',
    tags=['arithmetic'],
    signature='long quadratic(long a, long b, long c, long x)',
    intro='Write the function `quadratic`, which evaluates the polynomial a·x² + b·x + c at `x`.',
    details='Every argument is between -10⁶ and 10⁶, so the value and every partial result fit in a `long`.',
    hint='Return a*x*x + b*x + c.',
    reference='''
quadratic:
        madd    x0, x0, x3, x1  // a*x + b
        madd    x0, x0, x3, x2  // (a*x + b)*x + c
        ret
''',
    oracle=lambda a, b, c, x: a * x * x + b * x + c,
    edges=[
        ('x-squared', {'a': 1, 'b': 0, 'c': 0, 'x': 5}),
        ('all-terms', {'a': 2, 'b': -3, 'c': 1, 'x': 4}),
        ('constant', {'a': 0, 'b': 0, 'c': 7, 'x': 123}),
        ('negative-x', {'a': -1, 'b': 2, 'c': -3, 'x': -2}),
        ('at-zero', {'a': 1, 'b': 1, 'c': 1, 'x': 0}),
        ('largest', {'a': M6, 'b': M6, 'c': M6, 'x': M6}),
        ('most-negative', {'a': -M6, 'b': -M6, 'c': -M6, 'x': M6}),
        ('square-of-negative', {'a': M6, 'b': 0, 'c': 0, 'x': -M6}),
        ('square-is-2-to-32', {'a': 1, 'b': 0, 'c': 0, 'x': 65536}),
        ('linear-only', {'a': 0, 'b': -M6, 'c': 5, 'x': -M6}),
        ('x-is-minus-one', {'a': 3, 'b': 4, 'c': 0, 'x': -1}),
    ],
    gen=lambda r: {k: num(r, -M6, M6) for k in 'abcx'},
    mutants=[lambda a, b, c, x: a * x + b * x + c, lambda a, b, c, x: a * x * x + b * x,
             lambda a, b, c, x: s32(a * x * x + b * x + c)],
)

problem(
    slug='time-to-seconds', title='Time in Seconds', difficulty='easy', tags=['arithmetic'],
    signature='long toSeconds(long days, long hours, long minutes, long seconds)',
    intro='Write the function `toSeconds`, which converts a duration given in days, hours, minutes and seconds into a number of seconds. A day has 24 hours, an hour 60 minutes and a minute 60 seconds.',
    details='Each argument is between 0 and 10¹². The parts need not be normalized: `hours` can be 25 and `minutes` can be 90.',
    hint='Return the total number of seconds.',
    reference='''
toSeconds:
        mov     x4, 24
        madd    x1, x0, x4, x1  // hours += days * 24
        mov     x4, 60
        madd    x2, x1, x4, x2  // minutes += hours * 60
        madd    x0, x2, x4, x3  // seconds += minutes * 60
        ret
''',
    oracle=lambda days, hours, minutes, seconds: ((days * 24 + hours) * 60 + minutes) * 60 + seconds,
    edges=[
        ('minute-and-a-half', {'days': 0, 'hours': 0, 'minutes': 1, 'seconds': 30}),
        ('one-day', {'days': 1, 'hours': 0, 'minutes': 0, 'seconds': 0}),
        ('nothing', {'days': 0, 'hours': 0, 'minutes': 0, 'seconds': 0}),
        ('every-part', {'days': 2, 'hours': 3, 'minutes': 4, 'seconds': 5}),
        ('not-normalized', {'days': 0, 'hours': 25, 'minutes': 0, 'seconds': 0}),
        ('seconds-only', {'days': 0, 'hours': 0, 'minutes': 0, 'seconds': 59}),
        ('just-under-an-hour', {'days': 0, 'hours': 0, 'minutes': 59, 'seconds': 59}),
        ('just-under-a-day', {'days': 0, 'hours': 23, 'minutes': 59, 'seconds': 59}),
        ('exactly-2-to-32', {'days': 49710, 'hours': 6, 'minutes': 28, 'seconds': 16}),
        ('many-days', {'days': 10**12, 'hours': 0, 'minutes': 0, 'seconds': 0}),
        ('large-parts', {'days': 0, 'hours': 10**12, 'minutes': 10**12, 'seconds': 10**12}),
        ('ninety-minutes', {'days': 0, 'hours': 0, 'minutes': 90, 'seconds': 0}),
    ],
    gen=lambda r: {k: num(r, 0, 10**12) for k in ('days', 'hours', 'minutes', 'seconds')},
    mutants=[lambda days, hours, minutes, seconds: days * 86400 + hours * 3600 + minutes * 60,
             lambda days, hours, minutes, seconds: (days * 24 + hours) * 60 + minutes * 60 + seconds,
             lambda days, hours, minutes, seconds: s32(days * 86400 + hours * 3600 + minutes * 60 + seconds)],
)


def _remainder_input(r):
    while True:
        a, b = num(r, LMIN, LMAX), num(r, LMIN, LMAX)
        if b != 0 and not (a == LMIN and b == -1):
            return {'a': a, 'b': b}


problem(
    slug='truncated-remainder', title='Remainder', difficulty='easy',
    tags=['arithmetic', 'division'],
    signature='long remainderOf(long a, long b)',
    intro="Write the function `remainderOf`, which returns `a % b` as C computes it. C's division truncates toward zero, so the remainder has the sign of `a` (or is 0), and `a == (a / b) * b + a % b`.",
    details='`b` is never 0, and the pair `a = LONG_MIN`, `b = -1` never occurs.',
    hint='Return a % b, as C computes it.',
    reference='''
remainderOf:
        sdiv    x2, x0, x1      // q = a / b, truncated toward zero
        msub    x0, x2, x1, x0  // a - q * b
        ret
''',
    oracle=lambda a, b: tmod(a, b),
    edges=[
        ('positive', {'a': 17, 'b': 5}),
        ('negative-dividend', {'a': -17, 'b': 5}),
        ('negative-divisor', {'a': 17, 'b': -5}),
        ('both-negative', {'a': -17, 'b': -5}),
        ('exact', {'a': 20, 'b': 5}),
        ('zero-dividend', {'a': 0, 'b': 7}),
        ('smaller-dividend', {'a': 3, 'b': 10}),
        ('smaller-negative-dividend', {'a': -3, 'b': 10}),
        ('long-max-by-two', {'a': LMAX, 'b': 2}),
        ('long-min-by-two', {'a': LMIN, 'b': 2}),
        ('long-min-by-three', {'a': LMIN, 'b': 3}),
        ('long-min-by-long-max', {'a': LMIN, 'b': LMAX}),
        ('long-max-by-long-min', {'a': LMAX, 'b': LMIN}),
        ('divide-by-minus-one', {'a': 5, 'b': -1}),
        ('past-32-bits', {'a': 4294967297, 'b': 4294967296}),
    ],
    gen=_remainder_input,
    mutants=[lambda a, b: a % b, lambda a, b: abs(tmod(a, b)),
             lambda a, b: tmod(s32(a), s32(b)) if s32(b) else 0],
)


def _floor_mutant(a, b):
    q = tdiv(a, b)
    return q - 1 if tmod(a, b) and a < 0 else q


problem(
    slug='floor-division', title='Floor Division', difficulty='medium',
    tags=['arithmetic', 'division', 'comparisons'],
    signature='long floorDiv(long a, long b)',
    intro="Write the function `floorDiv`, which returns ⌊a / b⌋: the quotient rounded toward negative infinity. C's `/` and AArch64's `sdiv` round toward zero instead, so the two differ when the quotient is negative and not exact: ⌊-7 / 2⌋ is -4, but -7 / 2 is -3 in C.",
    details='`b` is never 0, and the pair `a = LONG_MIN`, `b = -1` never occurs.',
    hint='Return a / b rounded toward negative infinity.',
    reference='''
floorDiv:
        sdiv    x2, x0, x1      // q = a / b, truncated toward zero
        msub    x3, x2, x1, x0  // r = a - q * b
        cbz     x3, floorDone   // exact: truncating is flooring
        eor     x4, x3, x1      // r and b have opposite signs
        cmp     x4, 0           //   exactly when the true quotient is negative
        b.ge    floorDone
        sub     x2, x2, 1       // round down instead of toward zero
floorDone:
        mov     x0, x2
        ret
''',
    oracle=lambda a, b: a // b,
    edges=[
        ('positive', {'a': 7, 'b': 2}),
        ('negative-dividend', {'a': -7, 'b': 2}),
        ('negative-divisor', {'a': 7, 'b': -2}),
        ('both-negative', {'a': -7, 'b': -2}),
        ('exact-negative', {'a': -6, 'b': 3}),
        ('zero-dividend', {'a': 0, 'b': -5}),
        ('exact-negative-divisor', {'a': 6, 'b': -3}),
        ('minus-one-by-long-max', {'a': -1, 'b': LMAX}),
        ('one-by-long-min', {'a': 1, 'b': LMIN}),
        ('long-min-by-two', {'a': LMIN, 'b': 2}),
        ('long-min-by-long-max', {'a': LMIN, 'b': LMAX}),
        ('long-max-by-long-min', {'a': LMAX, 'b': LMIN}),
        ('long-max-by-minus-one', {'a': LMAX, 'b': -1}),
        ('long-min-by-one', {'a': LMIN, 'b': 1}),
        ('minus-one-by-one', {'a': -1, 'b': 1}),
        ('minus-one-by-minus-one', {'a': -1, 'b': -1}),
        ('long-min-by-three', {'a': LMIN, 'b': 3}),
    ],
    gen=_remainder_input,
    mutants=[tdiv, _floor_mutant, lambda a, b: tdiv(a, b) - (1 if a * b < 0 else 0)],
)

E62 = 1 << 62
E32 = 1 << 32


def _round_input(r):
    m = num(r, 1, E32)
    if r.random() < 0.3:
        return {'n': m * num(r, 0, E62 // m), 'm': m}
    return {'n': num(r, 0, E62), 'm': m}


problem(
    slug='round-up-to-multiple', title='Round Up to a Multiple', difficulty='easy',
    tags=['arithmetic', 'division'],
    signature='long roundUp(long n, long m)',
    intro='Write the function `roundUp`, which returns the smallest multiple of `m` that is greater than or equal to `n`. A number that is already a multiple of `m` is returned unchanged.',
    details='`n` is between 0 and 2⁶², and `m` is between 1 and 2³².',
    hint='Return the smallest multiple of m that is >= n.',
    reference='''
roundUp:
        add     x2, x0, x1      // n + m - 1 ...
        sub     x2, x2, 1
        udiv    x2, x2, x1      // ... divided by m is the number of multiples
        mul     x0, x2, x1
        ret
''',
    oracle=lambda n, m: -(-n // m) * m,
    edges=[
        ('round-up', {'n': 10, 'm': 4}),
        ('already-a-multiple', {'n': 12, 'm': 4}),
        ('zero', {'n': 0, 'm': 7}),
        ('small-n', {'n': 1, 'm': 1000}),
        ('m-is-one', {'n': 5, 'm': 1}),
        ('n-equals-m', {'n': 7, 'm': 7}),
        ('one-past', {'n': 8, 'm': 7}),
        ('largest-exact', {'n': E62, 'm': E32}),
        ('largest-rounded', {'n': E62 - 1, 'm': E32}),
        ('largest-n', {'n': E62, 'm': 3}),
        ('one-short', {'n': 999, 'm': 1000}),
        ('one-over', {'n': 1001, 'm': 1000}),
        ('past-32-bits', {'n': E32 + 1, 'm': E32}),
        ('result-is-2-to-32', {'n': 4294967295, 'm': 2}),
    ],
    gen=_round_input,
    mutants=[lambda n, m: (n // m + 1) * m, lambda n, m: n // m * m,
             lambda n, m: s32(-(-n // m) * m)],
)

E17 = 10**17
problem(
    slug='celsius-to-fahrenheit', title='Celsius to Fahrenheit', difficulty='easy',
    tags=['arithmetic', 'division'],
    signature='long celsiusToFahrenheit(long c)',
    intro='Write the function `celsiusToFahrenheit`, which converts a whole-number temperature in degrees Celsius to Fahrenheit, exactly as the C expression `c * 9 / 5 + 32` does: multiply by 9 first, then divide by 5 with C\'s division, which truncates toward zero, then add 32.',
    details='`c` is between -10¹⁷ and 10¹⁷.',
    hint='Return c * 9 / 5 + 32, as C computes it.',
    reference='''
celsiusToFahrenheit:
        mov     x1, 9
        mul     x0, x0, x1      // c * 9
        mov     x1, 5
        sdiv    x0, x0, x1      // / 5, truncated toward zero
        add     x0, x0, 32
        ret
''',
    oracle=lambda c: tdiv(c * 9, 5) + 32,
    edges=[
        ('boiling', {'c': 100}),
        ('freezing', {'c': 0}),
        ('minus-forty', {'c': -40}),
        ('body', {'c': 37}),
        ('negative-rounds-up', {'c': -17}),
        ('one', {'c': 1}),
        ('minus-one', {'c': -1}),
        ('two', {'c': 2}),
        ('minus-two', {'c': -2}),
        ('absolute-zero', {'c': -273}),
        ('largest', {'c': E17}),
        ('smallest', {'c': -E17}),
        ('five', {'c': 5}),
        ('minus-five', {'c': -5}),
        ('past-32-bits', {'c': 300000000}),
    ],
    gen=lambda r: {'c': num(r, -E17, E17)},
    mutants=[lambda c: c * 9 // 5 + 32, lambda c: tdiv(c, 5) * 9 + 32,
             lambda c: tdiv(s32(c * 9), 5) + 32],
)

problem(
    slug='widening-multiply', title='Widening Multiply', difficulty='easy',
    tags=['arithmetic', 'int'],
    signature='long widenMultiply(int a, int b)',
    intro='Write the function `widenMultiply`, which returns the exact product of two 32-bit `int`s as a 64-bit `long`. The product of two `int`s can need up to 64 bits, so multiplying in 32-bit registers is not enough.',
    details='`a` and `b` are any `int`s. The calling convention only guarantees the low 32 bits of an `int` argument: read them from `w0` and `w1`, and sign-extend them (or use an instruction that does).',
    hint='Return the exact 64-bit product.',
    reference='''
widenMultiply:
        smull   x0, w0, w1      // signed 32 x 32 -> 64-bit product
        ret
''',
    oracle=lambda a, b: a * b,
    edges=[
        ('small', {'a': 6, 'b': 7}),
        ('one-negative', {'a': -6, 'b': 7}),
        ('zero', {'a': 0, 'b': IMIN}),
        ('product-is-2-to-32', {'a': 65536, 'b': 65536}),
        ('both-negative', {'a': -1, 'b': -1}),
        ('int-min-squared', {'a': IMIN, 'b': IMIN}),
        ('int-max-squared', {'a': IMAX, 'b': IMAX}),
        ('min-times-max', {'a': IMIN, 'b': IMAX}),
        ('max-times-minus-one', {'a': IMAX, 'b': -1}),
        ('min-times-minus-one', {'a': IMIN, 'b': -1}),
        ('just-past-int', {'a': 46341, 'b': 46341}),
        ('negative-large', {'a': -100000, 'b': 300000}),
    ],
    gen=lambda r: {'a': num(r, IMIN, IMAX), 'b': num(r, IMIN, IMAX)},
    mutants=[lambda a, b: s32(a * b), lambda a, b: (a * b) & 0xFFFFFFFF,
             lambda a, b: s64((a & 0xFFFFFFFF) * (b & 0xFFFFFFFF))],
)

problem(
    slug='overflow-safe-average', title='Overflow-Safe Average', difficulty='medium',
    tags=['arithmetic', 'bit-manipulation'],
    signature='long average(long a, long b)',
    intro='Write the function `average`, which returns ⌊(a + b) / 2⌋, the average rounded toward negative infinity, for every pair of `long`s. Computing `a + b` first is not enough: the sum of two large `long`s does not fit in 64 bits.',
    details='`a` and `b` are any `long`s. The result always fits in a `long`.',
    hint='Return floor((a + b) / 2) without overflowing.',
    reference='''
average:
        and     x2, x0, x1          // bits a and b share: they add to 2 * (a & b)
        eor     x3, x0, x1          // bits only one has: they add to a ^ b
        add     x0, x2, x3, asr 1   // (a & b) + floor((a ^ b) / 2)
        ret
''',
    oracle=lambda a, b: (a + b) // 2,
    edges=[
        ('even-sum', {'a': 4, 'b': 8}),
        ('odd-sum', {'a': 3, 'b': 4}),
        ('negative-odd-sum', {'a': -3, 'b': -4}),
        ('half-rounds-down', {'a': -3, 'b': 4}),
        ('minus-half-rounds-down', {'a': -4, 'b': 3}),
        ('long-max-twice', {'a': LMAX, 'b': LMAX}),
        ('long-min-twice', {'a': LMIN, 'b': LMIN}),
        ('max-and-min', {'a': LMAX, 'b': LMIN}),
        ('max-and-one-less', {'a': LMAX, 'b': LMAX - 1}),
        ('max-and-one', {'a': LMAX, 'b': 1}),
        ('min-and-minus-one', {'a': LMIN, 'b': -1}),
        ('zeros', {'a': 0, 'b': 0}),
        ('one-two', {'a': 1, 'b': 2}),
        ('minus-one-minus-two', {'a': -1, 'b': -2}),
        ('2-to-62-twice', {'a': E62, 'b': E62}),
    ],
    gen=lambda r: {'a': num(r, LMIN, LMAX), 'b': num(r, LMIN, LMAX)},
    mutants=[lambda a, b: s64(a + b) >> 1, lambda a, b: tdiv(a + b, 2),
             lambda a, b: a // 2 + b // 2, lambda a, b: tdiv(a, 2) + tdiv(b, 2)],
)


# --- Comparisons ---------------------------------------------------------------

def _sign(n):
    return (n > 0) - (n < 0)


problem(
    slug='sign-of', title='Sign of a Number', difficulty='easy', tags=['comparisons', 'flags'],
    signature='long signOf(long n)',
    intro='Write the function `signOf`, which returns -1 if `n` is negative, 0 if it is zero and 1 if it is positive.',
    details='`n` is any `long`.',
    hint='Return -1, 0 or 1.',
    reference='''
signOf:
        cmp     x0, 0
        cset    x1, gt          // 1 when n > 0, else 0
        csinv   x0, x1, xzr, ge // n < 0: ~0 = -1
        ret
''',
    oracle=_sign,
    edges=[
        ('positive', {'n': 42}),
        ('negative', {'n': -42}),
        ('zero', {'n': 0}),
        ('long-min', {'n': LMIN}),
        ('long-max', {'n': LMAX}),
        ('one', {'n': 1}),
        ('minus-one', {'n': -1}),
        ('2-to-32', {'n': E32}),
        ('minus-2-to-32', {'n': -E32}),
        ('2-to-31', {'n': 1 << 31}),
        ('minus-2-to-31', {'n': -(1 << 31)}),
    ],
    gen=lambda r: {'n': num(r, LMIN, LMAX)},
    mutants=[lambda n: _sign(s32(n)), lambda n: -1 if n < 0 else 1, lambda n: n >> 63],
)


def _clamp_input(r):
    lo, hi = sorted((num(r, LMIN, LMAX), num(r, LMIN, LMAX)))
    if r.random() < 0.5:
        lo, hi = sorted((num(r, -1000, 1000), num(r, -1000, 1000)))
    x = r.choice([num(r, LMIN, LMAX), num(r, lo, hi), lo, hi, num(r, -2000, 2000)])
    return {'x': x, 'lo': lo, 'hi': hi}


def _clamp_unsigned(x, lo, hi):
    if u64(x) < u64(lo):
        return lo
    return hi if u64(x) > u64(hi) else x


problem(
    slug='clamp', title='Clamp to a Range', difficulty='easy', tags=['comparisons'],
    signature='long clamp(long x, long lo, long hi)',
    intro='Write the function `clamp`, which returns `x` limited to the range from `lo` to `hi`: `lo` if `x` is below it, `hi` if `x` is above it, and `x` itself otherwise.',
    details='`lo` is less than or equal to `hi`. All three are signed `long`s.',
    hint='Return x limited to [lo, hi].',
    reference='''
clamp:
        cmp     x0, x1
        csel    x0, x1, x0, lt  // below lo: lo
        cmp     x0, x2
        csel    x0, x2, x0, gt  // above hi: hi
        ret
''',
    oracle=lambda x, lo, hi: max(lo, min(x, hi)),
    edges=[
        ('inside', {'x': 5, 'lo': 0, 'hi': 10}),
        ('below', {'x': -3, 'lo': 0, 'hi': 10}),
        ('above', {'x': 15, 'lo': 0, 'hi': 10}),
        ('single-point', {'x': 7, 'lo': 7, 'hi': 7}),
        ('negative-range', {'x': -50, 'lo': -100, 'hi': -10}),
        ('long-min', {'x': LMIN, 'lo': -5, 'hi': 5}),
        ('long-max', {'x': LMAX, 'lo': -5, 'hi': 5}),
        ('whole-range', {'x': 0, 'lo': LMIN, 'hi': LMAX}),
        ('minus-one-below-zero', {'x': -1, 'lo': 0, 'hi': LMAX}),
        ('at-lo', {'x': 10, 'lo': 10, 'hi': 20}),
        ('at-hi', {'x': 20, 'lo': 10, 'hi': 20}),
        ('negative-lo', {'x': 5, 'lo': -1, 'hi': 3}),
    ],
    gen=_clamp_input,
    mutants=[_clamp_unsigned, lambda x, lo, hi: min(lo, max(x, hi)),
             lambda x, lo, hi: min(x, hi)],
)


def _median_strict(a, b, c):
    if a < b < c or c < b < a:
        return b
    if b < a < c or c < a < b:
        return a
    return c


def _median_unsigned(a, b, c):
    return sorted((a, b, c), key=u64)[1]


def _three_values(r):
    pool = [num(r, LMIN, LMAX), num(r, -20, 20), num(r, -20, 20)]
    return {k: r.choice(pool) if r.random() < 0.3 else num(r, LMIN, LMAX) for k in 'abc'}


problem(
    slug='median-of-three', title='Median of Three', difficulty='medium',
    tags=['comparisons'],
    signature='long median3(long a, long b, long c)',
    intro='Write the function `median3`, which returns the middle value of `a`, `b` and `c`: the one that would be second if the three were sorted. Values may repeat; the median of 5, 5 and 1 is 5.',
    details='The arguments are any signed `long`s.',
    hint='Return the middle of the three values.',
    reference='''
median3:
        cmp     x0, x1
        csel    x3, x0, x1, lt  // lo = min(a, b)
        csel    x4, x1, x0, lt  // hi = max(a, b)
        cmp     x4, x2
        csel    x4, x4, x2, lt  // min(hi, c)
        cmp     x3, x4
        csel    x0, x3, x4, gt  // max(lo, min(hi, c))
        ret
''',
    oracle=lambda a, b, c: sorted((a, b, c))[1],
    edges=[
        ('ascending', {'a': 1, 'b': 2, 'c': 3}),
        ('rotated', {'a': 3, 'b': 1, 'c': 2}),
        ('repeated-max', {'a': 5, 'b': 5, 'c': 1}),
        ('negatives', {'a': -1, 'b': -5, 'c': -3}),
        ('all-equal', {'a': 7, 'b': 7, 'c': 7}),
        ('middle-first', {'a': 2, 'b': 3, 'c': 1}),
        ('middle-first-2', {'a': 2, 'b': 1, 'c': 3}),
        ('middle-last', {'a': 1, 'b': 3, 'c': 2}),
        ('descending', {'a': 3, 'b': 2, 'c': 1}),
        ('repeated-max-2', {'a': 1, 'b': 5, 'c': 5}),
        ('repeated-max-3', {'a': 5, 'b': 1, 'c': 5}),
        ('repeated-min', {'a': 1, 'b': 1, 'c': 5}),
        ('extremes', {'a': LMIN, 'b': LMAX, 'c': 0}),
        ('signs', {'a': -1, 'b': 1, 'c': 0}),
        ('extremes-2', {'a': LMAX, 'b': LMIN, 'c': -1}),
    ],
    gen=_three_values,
    mutants=[_median_strict, _median_unsigned, lambda a, b, c: b],
)


def _pair(r):
    a = num(r, LMIN, LMAX)
    return {'a': a, 'b': a if r.random() < 0.1 else num(r, LMIN, LMAX)}


problem(
    slug='unsigned-less-than', title='Unsigned Less Than', difficulty='medium',
    tags=['comparisons', 'unsigned'],
    signature='int unsignedLess(long a, long b)',
    intro='Write the function `unsignedLess`, which returns 1 if `a` is less than `b` when both are read as **unsigned** 64-bit numbers, and 0 otherwise. As unsigned numbers, a negative `long` is larger than every non-negative one: -1 is 2⁶⁴ − 1.',
    details='`a` and `b` are any 64-bit values, passed as `long`s.',
    hint='Return 1 if a < b as unsigned numbers, else 0.',
    reference='''
unsignedLess:
        cmp     x0, x1
        cset    w0, lo          // lo: unsigned lower
        ret
''',
    oracle=lambda a, b: int(u64(a) < u64(b)),
    edges=[
        ('smaller', {'a': 1, 'b': 2}),
        ('larger', {'a': 2, 'b': 1}),
        ('minus-one-is-huge', {'a': -1, 'b': 1}),
        ('one-below-minus-one', {'a': 1, 'b': -1}),
        ('equal', {'a': 5, 'b': 5}),
        ('zero-below-all-ones', {'a': 0, 'b': -1}),
        ('long-max-below-long-min', {'a': LMAX, 'b': LMIN}),
        ('long-min-above-long-max', {'a': LMIN, 'b': LMAX}),
        ('zeros', {'a': 0, 'b': 0}),
        ('minus-two-below-minus-one', {'a': -2, 'b': -1}),
        ('minus-one-above-minus-two', {'a': -1, 'b': -2}),
        ('long-min-below-minus-one', {'a': LMIN, 'b': -1}),
        ('zero-below-long-min', {'a': 0, 'b': LMIN}),
        ('high-bits-matter', {'a': E32, 'b': 1}),
    ],
    gen=_pair,
    mutants=[lambda a, b: int(a < b), lambda a, b: int(u64(a) <= u64(b)),
             lambda a, b: int((a & 0xFFFFFFFF) < (b & 0xFFFFFFFF))],
)

problem(
    slug='three-way-compare', title='Three-Way Compare', difficulty='easy',
    tags=['comparisons', 'flags'],
    signature='int compareLongs(long a, long b)',
    intro='Write the function `compareLongs`, which returns -1 if `a < b`, 0 if `a == b` and 1 if `a > b`, comparing them as signed `long`s. Beware of computing `a - b` and testing its sign: the subtraction can overflow.',
    details='`a` and `b` are any `long`s.',
    hint='Return -1, 0 or 1.',
    reference='''
compareLongs:
        cmp     x0, x1
        cset    w0, gt          // 1 when a > b, else 0
        csinv   w0, w0, wzr, ge // a < b: ~0 = -1
        ret
''',
    oracle=lambda a, b: (a > b) - (a < b),
    edges=[
        ('less', {'a': 3, 'b': 7}),
        ('greater', {'a': 7, 'b': 3}),
        ('equal', {'a': 4, 'b': 4}),
        ('signs', {'a': -5, 'b': 5}),
        ('min-and-max', {'a': LMIN, 'b': LMAX}),
        ('max-and-min', {'a': LMAX, 'b': LMIN}),
        ('max-and-minus-one', {'a': LMAX, 'b': -1}),
        ('min-and-one', {'a': LMIN, 'b': 1}),
        ('zeros', {'a': 0, 'b': 0}),
        ('minus-one-and-zero', {'a': -1, 'b': 0}),
        ('high-bits-matter', {'a': E32, 'b': 0}),
        ('high-bits-matter-2', {'a': 0, 'b': E32 + 5}),
    ],
    gen=_pair,
    mutants=[lambda a, b: _sign(s64(a - b)), lambda a, b: _sign(s32(a - b)),
             lambda a, b: (u64(a) > u64(b)) - (u64(a) < u64(b))],
)


def _leap(year):
    return int(year % 4 == 0 and (year % 100 != 0 or year % 400 == 0))


def _year(r):
    step = r.choice([1, 4, 100, 400])
    return num(r, 1, 10**9 // step) * step


problem(
    slug='leap-year', title='Leap Year', difficulty='easy', tags=['comparisons', 'division'],
    signature='int isLeapYear(long year)',
    intro='Write the function `isLeapYear`, which returns 1 if `year` is a leap year in the Gregorian calendar and 0 otherwise. A year is a leap year if it is divisible by 4, except that a year divisible by 100 is not, unless it is also divisible by 400.',
    details='`year` is between 1 and 10⁹.',
    hint='Return 1 for a leap year, else 0.',
    reference='''
isLeapYear:
        mov     x1, 400
        udiv    x2, x0, x1
        msub    x2, x2, x1, x0  // year % 400
        cbz     x2, leapYes
        mov     x1, 100
        udiv    x2, x0, x1
        msub    x2, x2, x1, x0  // year % 100
        cbz     x2, leapNo
        tst     x0, 3           // year % 4 == 0?
        b.ne    leapNo
leapYes:
        mov     w0, 1
        ret
leapNo:
        mov     w0, 0
        ret
''',
    oracle=_leap,
    edges=[
        ('leap', {'year': 2024}),
        ('common', {'year': 2023}),
        ('century', {'year': 1900}),
        ('four-centuries', {'year': 2000}),
        ('next-century', {'year': 2100}),
        ('sixteen-hundred', {'year': 1600}),
        ('seventeen-hundred', {'year': 1700}),
        ('year-four', {'year': 4}),
        ('year-one', {'year': 1}),
        ('year-400', {'year': 400}),
        ('year-100', {'year': 100}),
        ('largest', {'year': 10**9}),
        ('large-century', {'year': 999999900}),
        ('large-odd', {'year': 999999999}),
    ],
    gen=lambda r: {'year': _year(r)},
    mutants=[lambda year: int(year % 4 == 0), lambda year: int(year % 4 == 0 and year % 100 != 0),
             lambda year: int(year % 400 == 0)],
)


def _triangle(a, b, c):
    if not (a + b > c and a + c > b and b + c > a):
        return 0
    if a == b == c:
        return 1
    return 2 if a == b or b == c or a == c else 3


def _triangle_input(r):
    kind = r.randrange(4)
    if kind == 0:
        return {k: num(r, -10**9, 10**9) for k in 'abc'}
    if kind == 1:   # degenerate: one side is the sum of the others
        x, y = num(r, 1, 5 * 10**8), num(r, 1, 5 * 10**8)
        sides = [x, y, x + y]
    elif kind == 2:  # isosceles or equilateral
        x = num(r, 1, 10**9)
        sides = [x, x, r.choice([x, num(r, 1, 10**9), r.randint(1, 2 * x - 1) if x < 5 * 10**8 else x])]
    else:
        x, y = num(r, 1, 10**9), num(r, 1, 10**9)
        lo, hi = abs(x - y) + 1, min(x + y - 1, 10**9)
        sides = [x, y, r.randint(lo, hi) if lo <= hi else x]
    r.shuffle(sides)
    return dict(zip('abc', sides))


problem(
    slug='triangle-kind', title='Kind of Triangle', difficulty='medium', tags=['comparisons'],
    signature='long triangleKind(long a, long b, long c)',
    intro='Write the function `triangleKind`, which classifies three side lengths. Return 0 if they do not form a triangle, 1 if the triangle is equilateral (three equal sides), 2 if it is isosceles (exactly two equal sides) and 3 if it is scalene (no equal sides). The sides form a triangle only when the sum of every two of them is **strictly** greater than the third; that also rules out zero and negative lengths.',
    details='Each argument is between -10⁹ and 10⁹.',
    hint='Return 0 (none), 1 (equilateral), 2 (isosceles) or 3 (scalene).',
    reference='''
triangleKind:
        add     x3, x0, x1
        cmp     x3, x2
        b.le    triNone         // a + b <= c
        add     x3, x0, x2
        cmp     x3, x1
        b.le    triNone         // a + c <= b
        add     x3, x1, x2
        cmp     x3, x0
        b.le    triNone         // b + c <= a
        cmp     x0, x1
        b.ne    triAB
        cmp     x1, x2
        b.ne    triIsosceles    // a == b != c
        mov     x0, 1           // a == b == c
        ret
triAB:
        cmp     x0, x2          // a != b: is c equal to either?
        b.eq    triIsosceles
        cmp     x1, x2
        b.eq    triIsosceles
        mov     x0, 3
        ret
triIsosceles:
        mov     x0, 2
        ret
triNone:
        mov     x0, 0
        ret
''',
    oracle=_triangle,
    edges=[
        ('scalene', {'a': 3, 'b': 4, 'c': 5}),
        ('isosceles', {'a': 2, 'b': 2, 'c': 3}),
        ('equilateral', {'a': 5, 'b': 5, 'c': 5}),
        ('degenerate', {'a': 1, 'b': 2, 'c': 3}),
        ('too-long', {'a': 1, 'b': 1, 'c': 5}),
        ('zeros', {'a': 0, 'b': 0, 'c': 0}),
        ('negatives', {'a': -1, 'b': -1, 'c': -1}),
        ('isosceles-bc', {'a': 3, 'b': 2, 'c': 2}),
        ('isosceles-ac', {'a': 2, 'b': 3, 'c': 2}),
        ('largest-equilateral', {'a': 10**9, 'b': 10**9, 'c': 10**9}),
        ('long-isosceles', {'a': 10**9, 'b': 10**9, 'c': 1}),
        ('long-isosceles-2', {'a': 1, 'b': 10**9, 'c': 10**9}),
        ('small-scalene', {'a': 2, 'b': 3, 'c': 4}),
        ('a-too-long', {'a': 5, 'b': 1, 'c': 1}),
        ('b-too-long', {'a': 1, 'b': 5, 'c': 1}),
        ('one-negative', {'a': -3, 'b': 4, 'c': 5}),
        ('large-degenerate', {'a': 10**9, 'b': 1, 'c': 10**9 - 1}),
    ],
    gen=_triangle_input,
    mutants=[lambda a, b, c: 0 if not (a + b >= c and a + c >= b and b + c >= a) else (1 if a == b == c else 2 if a == b or b == c or a == c else 3),
             lambda a, b, c: 0 if not (a + b > c and a + c > b and b + c > a) else (1 if a == b == c else 2 if a == b or b == c else 3),
             lambda a, b, c: 0 if not a + b > c else (1 if a == b == c else 2 if a == b or b == c or a == c else 3)],
)


def _days(month, year):
    if month == 2:
        return 29 if _leap(year) else 28
    return 30 if month in (4, 6, 9, 11) else 31


problem(
    slug='days-in-month', title='Days in a Month', difficulty='medium',
    tags=['comparisons', 'division'],
    signature='long daysInMonth(long month, long year)',
    intro='Write the function `daysInMonth`, which returns the number of days in a month of the Gregorian calendar. Months are numbered 1 (January) to 12 (December). April, June, September and November have 30 days; February has 29 in a leap year and 28 otherwise; every other month has 31. A year is a leap year if it is divisible by 4, except that a year divisible by 100 is not, unless it is also divisible by 400.',
    details='`month` is between 1 and 12, and `year` is between 1 and 10⁹.',
    hint='Return the number of days in that month.',
    reference='''
daysInMonth:
        cmp     x0, 2
        b.eq    dimFebruary
        cmp     x0, 4
        b.eq    dimThirty
        cmp     x0, 6
        b.eq    dimThirty
        cmp     x0, 9
        b.eq    dimThirty
        cmp     x0, 11
        b.eq    dimThirty
        mov     x0, 31
        ret
dimThirty:
        mov     x0, 30
        ret
dimFebruary:
        mov     x0, 29
        mov     x2, 400
        udiv    x3, x1, x2
        msub    x3, x3, x2, x1  // year % 400
        cbz     x3, dimDone     // divisible by 400: leap
        mov     x2, 100
        udiv    x3, x1, x2
        msub    x3, x3, x2, x1  // year % 100
        cbz     x3, dimCommon   // a century, but not a 400th year
        tst     x1, 3
        b.eq    dimDone         // divisible by 4: leap
dimCommon:
        mov     x0, 28
dimDone:
        ret
''',
    oracle=_days,
    edges=[
        ('january', {'month': 1, 'year': 2023}),
        ('february', {'month': 2, 'year': 2023}),
        ('leap-february', {'month': 2, 'year': 2024}),
        ('april', {'month': 4, 'year': 2024}),
        ('century-february', {'month': 2, 'year': 1900}),
        ('four-century-february', {'month': 2, 'year': 2000}),
        ('next-century-february', {'month': 2, 'year': 2100}),
        ('july', {'month': 7, 'year': 2023}),
        ('august', {'month': 8, 'year': 2023}),
        ('september', {'month': 9, 'year': 1}),
        ('december', {'month': 12, 'year': 10**9}),
        ('largest-february', {'month': 2, 'year': 10**9}),
        ('november', {'month': 11, 'year': 5}),
        ('june', {'month': 6, 'year': 1999}),
        ('october', {'month': 10, 'year': 2001}),
        ('march', {'month': 3, 'year': 4}),
        ('may', {'month': 5, 'year': 400}),
    ],
    gen=lambda r: {'month': r.choice([2, 2, r.randint(1, 12)]), 'year': _year(r)},
    mutants=[lambda month, year: 28 if month == 2 else _days(month, year),
             lambda month, year: (29 if year % 4 == 0 else 28) if month == 2 else _days(month, year),
             lambda month, year: (29 if _leap(year) else 28) if month == 2 else 31 - (month + 1) % 2],
)


def _overflow_input(r):
    kind = r.randrange(3)
    if kind == 0:
        return {'a': num(r, LMIN, LMAX), 'b': num(r, LMIN, LMAX)}
    a = num(r, 1 << 60, LMAX) * r.choice([1, -1])
    return {'a': max(a, LMIN), 'b': r.choice([1, -1]) * num(r, 1 << 60, LMAX)}


problem(
    slug='add-overflows', title='Detect Signed Overflow', difficulty='medium',
    tags=['comparisons', 'flags'],
    signature='int addOverflows(long a, long b)',
    intro='Write the function `addOverflows`, which returns 1 if `a + b` overflows a signed 64-bit `long`, that is, if the true sum is below `LONG_MIN` or above `LONG_MAX`, and 0 if the sum fits. Note that this is a different question from whether an unsigned addition carries out of bit 63.',
    details='`a` and `b` are any `long`s.',
    hint='Return 1 if a + b overflows, else 0.',
    reference='''
addOverflows:
        adds    x2, x0, x1      // set the flags from a + b
        cset    w0, vs          // V: signed overflow
        ret
''',
    oracle=lambda a, b: int(not LMIN <= a + b <= LMAX),
    edges=[
        ('small', {'a': 1, 'b': 2}),
        ('past-long-max', {'a': LMAX, 'b': 1}),
        ('below-long-min', {'a': LMIN, 'b': -1}),
        ('max-plus-min', {'a': LMAX, 'b': LMIN}),
        ('minus-ones', {'a': -1, 'b': -1}),
        ('max-plus-zero', {'a': LMAX, 'b': 0}),
        ('max-twice', {'a': LMAX, 'b': LMAX}),
        ('min-twice', {'a': LMIN, 'b': LMIN}),
        ('2-to-62-twice', {'a': E62, 'b': E62}),
        ('just-fits', {'a': E62, 'b': E62 - 1}),
        ('exactly-long-min', {'a': -E62, 'b': -E62}),
        ('just-below-long-min', {'a': -E62, 'b': -E62 - 1}),
        ('carry-without-overflow', {'a': -1, 'b': 1}),
        ('int-overflow-only', {'a': IMAX, 'b': 1}),
    ],
    gen=_overflow_input,
    mutants=[lambda a, b: int(u64(a) + u64(b) > M64),
             lambda a, b: int(not IMIN <= s32(a) + s32(b) <= IMAX),
             lambda a, b: int(s64(a + b) < a)],
)

problem(
    slug='clamp-to-byte', title='Clamp to a Byte', difficulty='easy', tags=['comparisons', 'int'],
    signature='int clampToByte(int x)',
    intro='Write the function `clampToByte`, which limits an `int` to the range of an unsigned byte: it returns 0 if `x` is negative, 255 if `x` is greater than 255, and `x` otherwise. Image code does this to keep a computed pixel value in range.',
    details='`x` is any `int`.',
    hint='Return x limited to 0..255.',
    reference='''
clampToByte:
        cmp     w0, 0
        csel    w0, wzr, w0, lt // below 0: 0
        mov     w1, 255
        cmp     w0, w1
        csel    w0, w1, w0, gt  // above 255: 255
        ret
''',
    oracle=lambda x: max(0, min(255, x)),
    edges=[
        ('inside', {'x': 100}),
        ('negative', {'x': -5}),
        ('too-large', {'x': 300}),
        ('zero', {'x': 0}),
        ('top', {'x': 255}),
        ('one-past-top', {'x': 256}),
        ('minus-one', {'x': -1}),
        ('int-min', {'x': IMIN}),
        ('int-max', {'x': IMAX}),
        ('one', {'x': 1}),
        ('just-under-top', {'x': 254}),
        ('low-byte-is-one', {'x': 257}),
        ('low-byte-is-zero', {'x': -256}),
    ],
    gen=lambda r: {'x': r.choice([num(r, IMIN, IMAX), num(r, -600, 600)])},
    mutants=[lambda x: x & 255, lambda x: min(255, x & 0xFFFFFFFF), lambda x: min(255, x)],
)
