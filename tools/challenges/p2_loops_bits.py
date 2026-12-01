"""Loop problems over integers, then bit manipulation."""
import math

from framework import LMAX, LMIN, M64, num, problem, s32, s64, tdiv, u64


# --- Loops -------------------------------------------------------------------

problem(
    slug='count-digits', title='Count Decimal Digits', difficulty='easy',
    tags=['loops', 'division'],
    signature='long countDigits(long n)',
    intro='Write the function `countDigits`, which returns how many decimal digits `n` has, ignoring its sign. Zero has one digit.',
    details='`n` is any `long`, including `LONG_MIN`, which has 19 digits.',
    hint='Return the number of decimal digits in n.',
    reference='''
countDigits:
        mov     x1, 0           // digits counted
        mov     x2, 10
digitLoop:
        sdiv    x0, x0, x2      // drop the last digit (works for negatives too)
        add     x1, x1, 1
        cbnz    x0, digitLoop   // a do-while loop, so 0 counts one digit
        mov     x0, x1
        ret
''',
    oracle=lambda n: len(str(abs(n))),
    edges=[
        ('five-digits', {'n': 12345}),
        ('negative', {'n': -907}),
        ('zero', {'n': 0}),
        ('one-digit', {'n': 9}),
        ('long-min', {'n': LMIN}),
        ('ten', {'n': 10}),
        ('ninety-nine', {'n': 99}),
        ('hundred', {'n': 100}),
        ('minus-one', {'n': -1}),
        ('long-max', {'n': LMAX}),
        ('ten-to-18', {'n': 10**18}),
        ('eighteen-nines', {'n': 10**18 - 1}),
        ('minus-ten-to-18', {'n': -10**18}),
        ('2-to-32', {'n': 1 << 32}),
    ],
    gen=lambda r: {'n': num(r, LMIN, LMAX)},
    mutants=[lambda n: len(str(abs(n))) if n else 0, lambda n: len(str(n)) if n > 0 else int(n == 0),
             lambda n: len(str(n))],
)


def _digit_sum(n):
    return sum(map(int, str(n)))


problem(
    slug='digit-sum', title='Sum of Digits', difficulty='easy', tags=['loops', 'division'],
    signature='long digitSum(long n)',
    intro='Write the function `digitSum`, which returns the sum of the decimal digits of `n`. For example, the digits of 1234 add up to 10.',
    details='`n` is between 0 and `LONG_MAX`.',
    hint='Return the sum of the decimal digits of n.',
    reference='''
digitSum:
        mov     x1, 0           // sum
        mov     x2, 10
sumLoop:
        cbz     x0, sumDone
        udiv    x3, x0, x2      // n / 10
        msub    x4, x3, x2, x0  // n % 10, the last digit
        add     x1, x1, x4
        mov     x0, x3
        b       sumLoop
sumDone:
        mov     x0, x1
        ret
''',
    oracle=_digit_sum,
    edges=[
        ('four-digits', {'n': 1234}),
        ('zero', {'n': 0}),
        ('one-digit', {'n': 9}),
        ('thousand', {'n': 1000}),
        ('long-max', {'n': LMAX}),
        ('nines', {'n': 99999}),
        ('ten', {'n': 10}),
        ('ten-to-18', {'n': 10**18}),
        ('descending', {'n': 987654321}),
        ('ones', {'n': 11111111111111111}),
        ('past-32-bits', {'n': 4294967299}),
    ],
    gen=lambda r: {'n': num(r, 0, LMAX)},
    mutants=[lambda n: _digit_sum(n) - int(str(n)[0]), lambda n: _digit_sum(n & 0xFFFFFFFF),
             lambda n: _digit_sum(n) - n % 10],
)


def _stop_at_zero(n):
    result = 0
    while n and n % 10:
        result = result * 10 + n % 10
        n //= 10
    return result


problem(
    slug='reverse-digits', title='Reverse the Digits', difficulty='easy',
    tags=['loops', 'division'],
    signature='long reverseDigits(long n)',
    intro='Write the function `reverseDigits`, which returns the number whose decimal digits are those of `n` in reverse order. Zeros at the end of `n` become leading zeros, which disappear: the reverse of 1200 is 21.',
    details='`n` is between 0 and 10¹⁸ − 1, so the result fits in a `long`.',
    hint='Return n with its decimal digits reversed.',
    reference='''
reverseDigits:
        mov     x1, 0           // reversed so far
        mov     x2, 10
reverseLoop:
        cbz     x0, reverseDone
        udiv    x3, x0, x2      // n / 10
        msub    x4, x3, x2, x0  // last digit
        madd    x1, x1, x2, x4  // reversed = reversed * 10 + digit
        mov     x0, x3
        b       reverseLoop
reverseDone:
        mov     x0, x1
        ret
''',
    oracle=lambda n: int(str(n)[::-1]),
    edges=[
        ('four-digits', {'n': 1234}),
        ('trailing-zeros', {'n': 1200}),
        ('zero', {'n': 0}),
        ('one-digit', {'n': 7}),
        ('inner-zero', {'n': 102}),
        ('ten', {'n': 10}),
        ('hundred-thousand', {'n': 100000}),
        ('eighteen-nines', {'n': 10**18 - 1}),
        ('ten-to-17', {'n': 10**17}),
        ('long-reverse', {'n': 123456789012345678}),
        ('palindrome', {'n': 12321}),
        ('past-32-bits', {'n': 9876543210}),
    ],
    gen=lambda r: {'n': num(r, 0, 10**18 - 1)},
    mutants=[_stop_at_zero, lambda n: s32(int(str(n)[::-1])), lambda n: int(str(n)[::-1][:-1] or '0')],
)


def _collatz(n, shortcut=False):
    steps = 0
    while n != 1:
        if n % 2:
            n = (3 * n + 1) // 2 if shortcut else 3 * n + 1
        else:
            n //= 2
        steps += 1
    return steps


problem(
    slug='collatz-steps', title='Collatz Steps', difficulty='easy', tags=['loops'],
    signature='long collatzSteps(long n)',
    intro='Write the function `collatzSteps`, which counts the steps the Collatz process takes to reach 1 from `n`. At each step, an even number is halved and an odd number `m` becomes 3m + 1. Starting from 6 the numbers are 6, 3, 10, 5, 16, 8, 4, 2, 1: eight steps.',
    details='`n` is between 1 and 100,000. Starting at 1 takes no steps.',
    hint='Return the number of steps from n to 1.',
    reference='''
collatzSteps:
        mov     x1, 0           // steps
collatzLoop:
        cmp     x0, 1
        b.eq    collatzDone
        tst     x0, 1
        b.ne    collatzOdd
        lsr     x0, x0, 1       // even: halve
        b       collatzNext
collatzOdd:
        add     x0, x0, x0, lsl 1  // 3m
        add     x0, x0, 1          // 3m + 1
collatzNext:
        add     x1, x1, 1
        b       collatzLoop
collatzDone:
        mov     x0, x1
        ret
''',
    oracle=_collatz,
    edges=[
        ('one', {'n': 1}),
        ('two', {'n': 2}),
        ('six', {'n': 6}),
        ('twenty-seven', {'n': 27}),
        ('seven', {'n': 7}),
        ('longest', {'n': 77031}),
        ('largest', {'n': 100000}),
        ('three', {'n': 3}),
        ('power-of-two', {'n': 65536}),
        ('ninety-seven', {'n': 97}),
        ('eight-seventy-one', {'n': 871}),
    ],
    gen=lambda r: {'n': num(r, 1, 100000)},
    mutants=[lambda n: _collatz(n) + 1, lambda n: _collatz(n, shortcut=True),
             lambda n: max(_collatz(n) - 1, 0)],
)

F = [0, 1]
while len(F) < 93:
    F.append(F[-1] + F[-2])


def _gcd_input(r):
    g = num(r, 1, 10**9)
    a, b = num(r, 0, LMAX // g), num(r, 0, LMAX // g)
    if a == 0 and b == 0:
        b = 1
    return {'a': a * g, 'b': b * g}


problem(
    slug='gcd', title='Greatest Common Divisor', difficulty='easy', tags=['loops', 'division'],
    signature='long gcd(long a, long b)',
    intro="Write the function `gcd`, which returns the greatest common divisor of `a` and `b` with Euclid's algorithm: while `b` is not 0, replace (`a`, `b`) with (`b`, `a % b`); then `a` is the answer.",
    details='`a` and `b` are between 0 and `LONG_MAX`, and are not both 0. gcd(a, 0) is a. Repeated subtraction instead of the remainder is far too slow for the largest inputs.',
    hint="Return gcd(a, b), by Euclid's algorithm.",
    reference='''
gcd:
gcdLoop:
        cbz     x1, gcdDone
        udiv    x2, x0, x1
        msub    x2, x2, x1, x0  // a % b
        mov     x0, x1          // a = b
        mov     x1, x2          // b = a % b
        b       gcdLoop
gcdDone:
        ret
''',
    oracle=math.gcd,
    edges=[
        ('common-factor', {'a': 12, 'b': 18}),
        ('coprime', {'a': 17, 'b': 5}),
        ('first-zero', {'a': 0, 'b': 9}),
        ('second-zero', {'a': 9, 'b': 0}),
        ('equal', {'a': 48, 'b': 48}),
        ('huge-and-one', {'a': 10**18, 'b': 1}),
        ('one-and-huge', {'a': 1, 'b': 10**18}),
        ('neighbours', {'a': 10**18, 'b': 10**18 - 1}),
        ('fibonacci-worst-case', {'a': F[92], 'b': F[91]}),
        ('powers-of-two', {'a': 1 << 62, 'b': 1 << 40}),
        ('zero-and-long-max', {'a': 0, 'b': LMAX}),
        ('long-max-pair', {'a': LMAX, 'b': LMAX - 1}),
        ('multiple', {'a': 7 * 10**15, 'b': 10**15}),
    ],
    gen=_gcd_input,
    mutants=[lambda a, b: min(a, b), lambda a, b: math.gcd(a, b) if a and b else 0,
             lambda a, b: math.gcd(a & 0xFFFFFFFF, b & 0xFFFFFFFF)],
)

problem(
    slug='fibonacci', title='Fibonacci Numbers', difficulty='easy', tags=['loops'],
    signature='long fibonacci(long n)',
    intro='Write the function `fibonacci`, which returns the Fibonacci number F(n), computed with a loop. F(0) = 0, F(1) = 1, and every later number is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8, 13, …',
    details='`n` is between 0 and 92; F(92) is the largest Fibonacci number that fits in a `long`.',
    hint='Return F(n), computed with a loop.',
    reference='''
fibonacci:
        mov     x1, 0           // F(i)
        mov     x2, 1           // F(i + 1)
fibLoop:
        cbz     x0, fibDone
        add     x3, x1, x2      // F(i + 2)
        mov     x1, x2
        mov     x2, x3
        sub     x0, x0, 1
        b       fibLoop
fibDone:
        mov     x0, x1
        ret
''',
    oracle=lambda n: F[n],
    edges=[
        ('zero', {'n': 0}),
        ('one', {'n': 1}),
        ('two', {'n': 2}),
        ('ten', {'n': 10}),
        ('fifty', {'n': 50}),
        ('largest', {'n': 92}),
        ('past-32-bits', {'n': 48}),
        ('three', {'n': 3}),
    ],
    gen=lambda r: {'n': r.randint(0, 92)},
    mutants=[lambda n: F[n + 1] if n < 92 else 0, lambda n: F[n - 1] if n else 0,
             lambda n: s32(F[n])],
)


def _isqrt_input(r):
    if r.random() < 0.5:
        k = num(r, 0, 10**9)
        return {'n': min(10**18, max(0, k * k + r.choice([-1, 0, 1, r.randint(-k, k)])))}
    return {'n': num(r, 0, 10**18)}


problem(
    slug='integer-square-root', title='Integer Square Root', difficulty='medium',
    tags=['loops', 'binary-search'],
    signature='long isqrt(long n)',
    intro='Write the function `isqrt`, which returns ⌊√n⌋: the largest `r` with r·r ≤ n.',
    details='`n` is between 0 and 10¹⁸, so the answer is at most 10⁹. Trying every candidate in turn takes far too long for the largest inputs: search for the answer, for example by binary search or by deciding its bits from the highest down.',
    hint='Return the largest r with r*r <= n.',
    reference='''
isqrt:
        mov     x1, 0           // root so far
        mov     x2, 1
        lsl     x2, x2, 29      // bit: 2^29 is the highest bit a root can have
sqrtLoop:
        add     x3, x1, x2      // try setting this bit
        mul     x4, x3, x3
        cmp     x4, x0
        csel    x1, x3, x1, ls  // keep it when (root + bit)^2 <= n
        lsr     x2, x2, 1
        cbnz    x2, sqrtLoop
        mov     x0, x1
        ret
''',
    oracle=math.isqrt,
    edges=[
        ('zero', {'n': 0}),
        ('one', {'n': 1}),
        ('below-a-square', {'n': 15}),
        ('square', {'n': 16}),
        ('above-a-square', {'n': 17}),
        ('largest', {'n': 10**18}),
        ('largest-minus-one', {'n': 10**18 - 1}),
        ('two', {'n': 2}),
        ('three', {'n': 3}),
        ('four', {'n': 4}),
        ('ninety-nine', {'n': 99}),
        ('hundred', {'n': 100}),
        ('large-square-minus-one', {'n': 999999999 ** 2 - 1}),
        ('large-square', {'n': 999999999 ** 2}),
        ('2-to-59', {'n': 1 << 59}),
    ],
    gen=_isqrt_input,
    mutants=[lambda n: int(math.sqrt(n)), lambda n: math.isqrt(n - 1) + 1 if n else 0,
             lambda n: round(math.sqrt(n))],
)

SIEVE_LIMIT = 250000
_composite = bytearray(SIEVE_LIMIT + 1)
_composite[0] = _composite[1] = 1
for _i in range(2, math.isqrt(SIEVE_LIMIT) + 1):
    if not _composite[_i]:
        _composite[_i * _i::_i] = b'\x01' * len(_composite[_i * _i::_i])
PRIMES = [i for i in range(SIEVE_LIMIT + 1) if not _composite[i]]


def _prime(n):
    return int(not _composite[n])


def _prime_strict_square(n):
    if n < 2:
        return 0
    d = 2
    while d * d < n:
        if n % d == 0:
            return 0
        d += 1
    return 1


def _prime_input(r):
    kind = r.randrange(3)
    if kind == 0:
        return {'n': r.choice(PRIMES)}
    if kind == 1:
        p = r.choice([q for q in PRIMES if q * q <= SIEVE_LIMIT])
        return {'n': p * p}
    return {'n': num(r, 0, SIEVE_LIMIT)}


problem(
    slug='is-prime', title='Is It Prime?', difficulty='medium', tags=['loops', 'division'],
    signature='int isPrime(long n)',
    intro='Write the function `isPrime`, which returns 1 if `n` is a prime number and 0 otherwise. A prime is a number greater than 1 whose only divisors are 1 and itself.',
    details='`n` is between 0 and 250,000. Testing divisors `d` only while d·d ≤ n is enough, and fast enough.',
    hint='Return 1 if n is prime, else 0.',
    reference='''
isPrime:
        cmp     x0, 2
        b.lt    primeNo         // 0 and 1 are not prime
        b.eq    primeYes        // 2 is
        tst     x0, 1
        b.eq    primeNo         // other even numbers are not
        mov     x1, 3           // odd divisors from 3
primeLoop:
        mul     x2, x1, x1
        cmp     x2, x0
        b.gt    primeYes        // no divisor up to sqrt(n)
        udiv    x3, x0, x1
        msub    x3, x3, x1, x0  // n % d
        cbz     x3, primeNo
        add     x1, x1, 2
        b       primeLoop
primeYes:
        mov     w0, 1
        ret
primeNo:
        mov     w0, 0
        ret
''',
    oracle=_prime,
    edges=[
        ('two', {'n': 2}),
        ('one', {'n': 1}),
        ('fifteen', {'n': 15}),
        ('ninety-seven', {'n': 97}),
        ('zero', {'n': 0}),
        ('three', {'n': 3}),
        ('four', {'n': 4}),
        ('nine', {'n': 9}),
        ('twenty-five', {'n': 25}),
        ('forty-nine', {'n': 49}),
        ('largest-prime', {'n': PRIMES[-1]}),
        ('square-of-prime', {'n': 499 * 499}),
        ('largest', {'n': 250000}),
        ('fermat-prime', {'n': 65537}),
        ('primorial', {'n': 30030}),
    ],
    gen=_prime_input,
    mutants=[lambda n: 1 if n == 1 else _prime(n), _prime_strict_square,
             lambda n: 0 if n == 2 else _prime(n)],
)


def _choose_divide_first(n, k):
    k = min(k, n - k)
    c = 1
    for i in range(1, k + 1):
        c = c // i * (n - k + i)
    return c


def _choose_input(r):
    n = r.randint(0, 60)
    return {'n': n, 'k': r.randint(0, n)}


def _factorial_wrap(n):
    f = 1
    for i in range(2, n + 1):
        f = s64(f * i)
    return f


problem(
    slug='binomial-coefficient', title='Binomial Coefficient', difficulty='medium',
    tags=['loops', 'division'],
    signature='long choose(long n, long k)',
    intro='Write the function `choose`, which returns the binomial coefficient C(n, k): the number of ways to choose `k` items from `n`. Computing n! / (k! (n − k)!) overflows long before the answer does. Instead build it up one factor at a time: after step `i` the running value is C(n − k + i, i), and multiplying by n − k + i and then dividing by `i` keeps it an exact integer.',
    details='`n` is between 0 and 60, and `k` is between 0 and `n`. With k replaced by min(k, n − k), every intermediate value of that loop fits in a `long`.',
    hint='Return C(n, k).',
    reference='''
choose:
        sub     x2, x0, x1      // n - k
        cmp     x1, x2
        csel    x1, x2, x1, gt  // k = min(k, n - k)
        sub     x2, x0, x1      // n - k for the new k
        mov     x3, 1           // c = C(n - k, 0)
        mov     x4, 1           // i
chooseLoop:
        cmp     x4, x1
        b.gt    chooseDone
        add     x5, x2, x4      // n - k + i
        mul     x3, x3, x5
        udiv    x3, x3, x4      // c = c * (n - k + i) / i, exactly
        add     x4, x4, 1
        b       chooseLoop
chooseDone:
        mov     x0, x3
        ret
''',
    oracle=math.comb,
    edges=[
        ('five-two', {'n': 5, 'k': 2}),
        ('choose-none', {'n': 10, 'k': 0}),
        ('choose-all', {'n': 10, 'k': 10}),
        ('zero-zero', {'n': 0, 'k': 0}),
        ('six-three', {'n': 6, 'k': 3}),
        ('largest', {'n': 60, 'k': 30}),
        ('sixty-one', {'n': 60, 'k': 1}),
        ('sixty-fifty-nine', {'n': 60, 'k': 59}),
        ('poker-hands', {'n': 52, 'k': 5}),
        ('forty-twenty', {'n': 40, 'k': 20}),
        ('large-k', {'n': 60, 'k': 45}),
        ('one-one', {'n': 1, 'k': 1}),
    ],
    gen=_choose_input,
    mutants=[_choose_divide_first, lambda n, k: math.comb(n, k - 1) if k else 1,
             lambda n, k: s64(tdiv(_factorial_wrap(n), s64(_factorial_wrap(k) * _factorial_wrap(n - k))) if s64(_factorial_wrap(k) * _factorial_wrap(n - k)) else 0)],
)


def _modpow_wrap(base, exp, mod):
    result, b = 1 % mod, base
    while exp:
        if exp & 1:
            result = u64(result * b) % mod
        b = u64(b * b) % mod
        exp >>= 1
    return result


B31 = (1 << 31) - 1


def _modpow_input(r):
    return {'base': num(r, 0, 10**18), 'exp': num(r, 0, 10**18), 'mod': num(r, 1, B31)}


problem(
    slug='modular-power', title='Modular Exponentiation', difficulty='medium',
    tags=['loops', 'division', 'bit-manipulation'],
    signature='long modPow(long base, long exp, long mod)',
    intro='Write the function `modPow`, which returns baseᵉˣᵖ mod `mod`. `exp` can be as large as 10¹⁸, so multiplying `exp` times is far too slow: use repeated squaring, which looks at the bits of `exp` one at a time. Reduce modulo `mod` after every multiplication so the numbers stay small.',
    details='`base` and `exp` are between 0 and 10¹⁸, and `mod` is between 1 and 2³¹ − 1, so the product of two numbers below `mod` fits in a `long`. Any power mod 1 is 0, and base⁰ is 1 (so 0⁰ mod m is 1 mod m).',
    hint='Return base^exp mod mod.',
    reference='''
modPow:
        udiv    x3, x0, x2
        msub    x0, x3, x2, x0  // base %= mod
        mov     x3, 1
        udiv    x4, x3, x2
        msub    x3, x4, x2, x3  // result = 1 % mod
powerLoop:
        cbz     x1, powerDone
        tbz     x1, 0, powerSquare
        mul     x3, x3, x0      // odd exponent: result *= base
        udiv    x4, x3, x2
        msub    x3, x4, x2, x3
powerSquare:
        mul     x0, x0, x0      // base = base^2 % mod
        udiv    x4, x0, x2
        msub    x0, x4, x2, x0
        lsr     x1, x1, 1
        b       powerLoop
powerDone:
        mov     x0, x3
        ret
''',
    oracle=pow,
    edges=[
        ('two-to-ten', {'base': 2, 'exp': 10, 'mod': 1000}),
        ('exponent-zero', {'base': 3, 'exp': 0, 'mod': 7}),
        ('small', {'base': 5, 'exp': 3, 'mod': 13}),
        ('mod-one', {'base': 10, 'exp': 9, 'mod': 1}),
        ('zero-to-zero', {'base': 0, 'exp': 0, 'mod': 5}),
        ('zero-base', {'base': 0, 'exp': 5, 'mod': 7}),
        ('largest', {'base': 10**18, 'exp': 10**18, 'mod': B31}),
        ('two-to-62', {'base': 2, 'exp': 62, 'mod': B31}),
        ('exponent-one', {'base': 7, 'exp': 1, 'mod': 3}),
        ('big-prime-mod', {'base': 123456789, 'exp': 2, 'mod': 1000000007}),
        ('zero-exponent-mod-one', {'base': 2, 'exp': 0, 'mod': 1}),
        ('huge-base-squared', {'base': 10**18 - 11, 'exp': 2, 'mod': B31}),
        ('fermat', {'base': 3, 'exp': 1000000006, 'mod': 1000000007}),
    ],
    gen=_modpow_input,
    mutants=[_modpow_wrap, lambda base, exp, mod: 1 if exp == 0 else pow(base, exp, mod),
             lambda base, exp, mod: pow(base, exp % mod, mod)],
)

E18 = 10**18


def _multiples_input(r):
    lo, hi = sorted((num(r, -E18, E18), num(r, -E18, E18)))
    if r.random() < 0.4:
        lo, hi = sorted((num(r, -200, 200), num(r, -200, 200)))
    k = num(r, 1, E18) if r.random() < 0.4 else num(r, 1, 50)
    return {'lo': lo, 'hi': hi, 'k': k}


problem(
    slug='count-multiples-in-range', title='Multiples in a Range', difficulty='medium',
    tags=['loops', 'division'],
    signature='long countMultiples(long lo, long hi, long k)',
    intro='Write the function `countMultiples`, which returns how many integers from `lo` to `hi`, inclusive, are divisible by `k`. The range can hold 2·10¹⁸ numbers, far too many to test one at a time: count the multiples up to `hi` and subtract those below `lo`, taking care with negative numbers.',
    details='`lo` and `hi` are between -10¹⁸ and 10¹⁸ with `lo` ≤ `hi`, and `k` is between 1 and 10¹⁸. Zero is a multiple of every `k`.',
    hint='Return how many x in [lo, hi] are divisible by k.',
    reference='''
countMultiples:
        sdiv    x3, x1, x2      // hi / k, truncated
        msub    x4, x3, x2, x1
        cmp     x4, 0
        cset    x4, lt
        sub     x3, x3, x4      // floor(hi / k): multiples of k up to hi, from 0
        sub     x0, x0, 1       // lo - 1
        sdiv    x5, x0, x2
        msub    x4, x5, x2, x0
        cmp     x4, 0
        cset    x4, lt
        sub     x5, x5, x4      // floor((lo - 1) / k)
        sub     x0, x3, x5
        ret
''',
    oracle=lambda lo, hi, k: hi // k - (lo - 1) // k,
    edges=[
        ('positive', {'lo': 1, 'hi': 10, 'k': 3}),
        ('across-zero', {'lo': -10, 'hi': 10, 'k': 5}),
        ('single-multiple', {'lo': 7, 'hi': 7, 'k': 7}),
        ('none', {'lo': 8, 'hi': 13, 'k': 7}),
        ('negative', {'lo': -7, 'hi': -1, 'k': 2}),
        ('only-zero', {'lo': 0, 'hi': 0, 'k': 1}),
        ('zero-is-a-multiple', {'lo': 0, 'hi': 0, 'k': 5}),
        ('everything', {'lo': -E18, 'hi': E18, 'k': 1}),
        ('three-huge', {'lo': -E18, 'hi': E18, 'k': E18}),
        ('one-huge', {'lo': 1, 'hi': E18, 'k': E18}),
        ('negative-single', {'lo': -5, 'hi': -5, 'k': 5}),
        ('negative-none', {'lo': -4, 'hi': -1, 'k': 5}),
        ('minus-one', {'lo': -1, 'hi': -1, 'k': 3}),
        ('negative-half', {'lo': -E18, 'hi': -1, 'k': 7}),
    ],
    gen=_multiples_input,
    mutants=[lambda lo, hi, k: tdiv(hi, k) - tdiv(lo - 1, k), lambda lo, hi, k: hi // k - lo // k,
             lambda lo, hi, k: (hi - lo) // k + 1],
)


# --- Bit manipulation ------------------------------------------------------------

def _popcount(x):
    return bin(u64(x)).count('1')


def _while_positive_popcount(x):
    count = 0
    while x > 0:
        count += x & 1
        x >>= 1
    return count


def _shifted(r):
    """A value with its set bits in a random window, as bit tricks need."""
    width = r.randint(1, 64)
    value = r.getrandbits(width) | 1
    return s64(value << r.randint(0, 64 - width))


problem(
    slug='pop-count', title='Count the 1 Bits', difficulty='easy',
    tags=['bit-manipulation', 'loops'],
    signature='long popCount(long x)',
    intro="Write the function `popCount`, which returns the number of bits that are 1 in `x`'s 64-bit two's complement representation. -1 has all 64 bits set.",
    details='`x` is any `long`.',
    hint='Return the number of 1 bits in x.',
    reference='''
popCount:
        mov     x1, 0           // count
popLoop:
        cbz     x0, popDone
        and     x2, x0, 1       // lowest bit
        add     x1, x1, x2
        lsr     x0, x0, 1       // logical shift: zeros come in from the top
        b       popLoop
popDone:
        mov     x0, x1
        ret
''',
    oracle=_popcount,
    edges=[
        ('zero', {'x': 0}),
        ('seven', {'x': 7}),
        ('minus-one', {'x': -1}),
        ('long-min', {'x': LMIN}),
        ('one-byte', {'x': 255}),
        ('long-max', {'x': LMAX}),
        ('2-to-32', {'x': 1 << 32}),
        ('alternating', {'x': 0x5555555555555555}),
        ('minus-two', {'x': -2}),
        ('one', {'x': 1}),
        ('high-half', {'x': s64(0xFFFFFFFF00000000)}),
    ],
    gen=lambda r: {'x': r.choice([num(r, LMIN, LMAX), _shifted(r)])},
    mutants=[lambda x: _popcount(x & 0xFFFFFFFF), _while_positive_popcount, lambda x: 64 - _popcount(x)],
)


def _ctz(x):
    return 64 if u64(x) == 0 else (u64(x) & -u64(x)).bit_length() - 1


problem(
    slug='trailing-zeros', title='Count Trailing Zeros', difficulty='easy',
    tags=['bit-manipulation'],
    signature='long trailingZeros(long x)',
    intro="Write the function `trailingZeros`, which returns the number of 0 bits below the lowest 1 bit of `x`. For 12, which is 1100 in binary, that is 2. Zero has no 1 bit, so the answer for 0 is all 64 bits.",
    details='`x` is any `long`.',
    hint='Return the number of trailing 0 bits (64 for 0).',
    reference='''
trailingZeros:
        rbit    x0, x0          // reverse the bits: trailing zeros become leading
        clz     x0, x0          // count leading zeros (64 for 0)
        ret
''',
    oracle=_ctz,
    edges=[
        ('eight', {'x': 8}),
        ('one', {'x': 1}),
        ('twelve', {'x': 12}),
        ('zero', {'x': 0}),
        ('long-min', {'x': LMIN}),
        ('minus-one', {'x': -1}),
        ('2-to-32', {'x': 1 << 32}),
        ('negative-power', {'x': -(1 << 40)}),
        ('six', {'x': 6}),
        ('2-to-62', {'x': 1 << 62}),
    ],
    gen=lambda r: {'x': _shifted(r)},
    mutants=[lambda x: 0 if x == 0 else _ctz(x), lambda x: 64 - u64(x).bit_length(),
             lambda x: _ctz(x & 0xFFFFFFFF) if x & 0xFFFFFFFF else 32],
)

problem(
    slug='power-of-two', title='Power of Two?', difficulty='easy', tags=['bit-manipulation'],
    signature='int isPowerOfTwo(long x)',
    intro='Write the function `isPowerOfTwo`, which returns 1 if `x` is a power of two (1, 2, 4, 8, …) and 0 otherwise. Zero and negative numbers are not powers of two, including `LONG_MIN`, even though only one of its bits is set.',
    details='`x` is any `long`.',
    hint='Return 1 if x is a power of two, else 0.',
    reference='''
isPowerOfTwo:
        cmp     x0, 0
        b.le    powerNo         // zero and negatives are not
        sub     x1, x0, 1
        tst     x0, x1          // a power of two shares no bits with x - 1
        cset    w0, eq
        ret
powerNo:
        mov     w0, 0
        ret
''',
    oracle=lambda x: int(x > 0 and x & (x - 1) == 0),
    edges=[
        ('sixty-four', {'x': 64}),
        ('zero', {'x': 0}),
        ('six', {'x': 6}),
        ('one', {'x': 1}),
        ('long-min', {'x': LMIN}),
        ('negative-power', {'x': -64}),
        ('2-to-62', {'x': 1 << 62}),
        ('long-max', {'x': LMAX}),
        ('2-to-32', {'x': 1 << 32}),
        ('two', {'x': 2}),
        ('three', {'x': 3}),
        ('minus-one', {'x': -1}),
        ('2-to-31', {'x': 1 << 31}),
        ('2-to-32-plus-one', {'x': (1 << 32) + 1}),
    ],
    gen=lambda r: {'x': r.choice([s64(1 << r.randint(0, 63)), _shifted(r), num(r, LMIN, LMAX)])},
    mutants=[lambda x: int(u64(x) & u64(x - 1) == 0), lambda x: int(_popcount(x) == 1),
             lambda x: int(s32(x) > 0 and s32(x) & (s32(x) - 1) == 0)],
)

problem(
    slug='floor-log2', title='Floor of log₂', difficulty='easy',
    tags=['bit-manipulation', 'loops'],
    signature='long floorLog2(long n)',
    intro='Write the function `floorLog2`, which returns ⌊log₂ n⌋: the position of the highest 1 bit of `n`, counting the lowest bit as position 0. For 1000, the highest bit is 512 = 2⁹, so the answer is 9.',
    details='`n` is between 1 and `LONG_MAX`.',
    hint='Return the position of the highest 1 bit.',
    reference='''
floorLog2:
        clz     x0, x0          // leading zeros
        mov     x1, 63
        sub     x0, x1, x0      // 63 - leading zeros
        ret
''',
    oracle=lambda n: n.bit_length() - 1,
    edges=[
        ('one', {'n': 1}),
        ('two', {'n': 2}),
        ('three', {'n': 3}),
        ('power', {'n': 1024}),
        ('thousand', {'n': 1000}),
        ('long-max', {'n': LMAX}),
        ('2-to-62', {'n': 1 << 62}),
        ('below-2-to-62', {'n': (1 << 62) - 1}),
        ('2-to-32', {'n': 1 << 32}),
        ('below-2-to-32', {'n': (1 << 32) - 1}),
        ('five', {'n': 5}),
    ],
    gen=lambda r: {'n': num(r, 1, LMAX)},
    mutants=[lambda n: n.bit_length(), lambda n: (n - 1).bit_length(),
             lambda n: (n & 0xFFFFFFFF).bit_length() - 1],
)


def _smear32(n):
    v = n - 1
    for shift in (1, 2, 4, 8, 16):
        v |= v >> shift
    return v + 1


problem(
    slug='next-power-of-two', title='Next Power of Two', difficulty='easy',
    tags=['bit-manipulation'],
    signature='long nextPowerOfTwo(long n)',
    intro='Write the function `nextPowerOfTwo`, which returns the smallest power of two that is greater than or equal to `n`. A power of two is returned unchanged.',
    details='`n` is between 1 and 2⁶², so the answer fits in a `long`.',
    hint='Return the smallest power of two >= n.',
    reference='''
nextPowerOfTwo:
        sub     x0, x0, 1       // n - 1, so a power of two maps to itself
        clz     x1, x0          // leading zeros of n - 1 (64 when n == 1)
        mov     x2, 64
        sub     x1, x2, x1      // bits needed for n - 1
        mov     x0, 1
        lsl     x0, x0, x1      // 2^bits
        ret
''',
    oracle=lambda n: 1 << (n - 1).bit_length(),
    edges=[
        ('five', {'n': 5}),
        ('eight', {'n': 8}),
        ('one', {'n': 1}),
        ('two', {'n': 2}),
        ('thousand', {'n': 1000}),
        ('three', {'n': 3}),
        ('largest', {'n': 1 << 62}),
        ('just-over-2-to-61', {'n': (1 << 61) + 1}),
        ('2-to-32', {'n': 1 << 32}),
        ('just-over-2-to-32', {'n': (1 << 32) + 1}),
        ('just-over-2-to-31', {'n': (1 << 31) + 1}),
    ],
    gen=lambda r: {'n': r.choice([num(r, 1, 1 << 62), 1 << r.randint(0, 62), (1 << r.randint(1, 61)) + r.choice([-1, 1])])},
    mutants=[lambda n: 1 << n.bit_length(), lambda n: 2 if n == 1 else 1 << (n - 1).bit_length(),
             _smear32],
)


def _field_input(r):
    length = r.randint(1, 64)
    return {'x': num(r, LMIN, LMAX), 'pos': r.randint(0, 64 - length), 'len': length}


def _extract(x, pos, len):
    return s64((u64(x) >> pos) & ((1 << len) - 1))


problem(
    slug='extract-bit-field', title='Extract a Bit Field', difficulty='medium',
    tags=['bit-manipulation'],
    signature='long extractBits(long x, long pos, long len)',
    intro="Write the function `extractBits`, which returns the `len`-bit field of `x` that starts at bit `pos` (bit 0 is the lowest), moved down to bit 0 and zero-extended. For example, bits 4 to 7 of 0xF0 are 1111, so `extractBits(0xF0, 4, 4)` is 15.",
    details='`len` is between 1 and 64, `pos` is at least 0, and `pos + len` is at most 64. When `len` is 64 the whole of `x` is the field. Watch out: AArch64 register shifts use only the low 6 bits of the shift amount, so shifting by 64 is the same as shifting by 0.',
    hint='Return bits pos .. pos+len-1 of x, zero-extended.',
    reference='''
extractBits:
        lsr     x0, x0, x1      // the field now starts at bit 0
        mov     x3, 64
        sub     x3, x3, x2      // 64 - len, between 0 and 63
        lsl     x0, x0, x3      // push the bits above the field out of the top
        lsr     x0, x0, x3      // and bring the field back down, zero-filled
        ret
''',
    oracle=_extract,
    edges=[
        ('nibble', {'x': 0xF0, 'pos': 4, 'len': 4}),
        ('middle', {'x': 0b101100, 'pos': 2, 'len': 3}),
        ('whole-word', {'x': -1, 'pos': 0, 'len': 64}),
        ('top-nibble', {'x': -1, 'pos': 60, 'len': 4}),
        ('one-byte', {'x': 0x12345678, 'pos': 8, 'len': 8}),
        ('sign-bit', {'x': LMIN, 'pos': 63, 'len': 1}),
        ('lowest-bit', {'x': 6, 'pos': 0, 'len': 1}),
        ('all-but-top', {'x': -1, 'pos': 0, 'len': 63}),
        ('high-half', {'x': -1, 'pos': 32, 'len': 32}),
        ('whole-positive', {'x': 0x0123456789ABCDEF, 'pos': 0, 'len': 64}),
        ('upper-bits-set', {'x': s64(0xFEDCBA9876543210), 'pos': 4, 'len': 8}),
    ],
    gen=_field_input,
    mutants=[lambda x, pos, len: s64((u64(x) >> pos) & ((1 << (len % 64)) - 1)),
             lambda x, pos, len: s64((u64(x) >> pos) & ((1 << min(len + 1, 64)) - 1)),
             lambda x, pos, len: _extract(x, min(pos + 1, 63), len) if pos + len < 64 else _extract(x, pos, len) + 1],
)


def _insert(x, field, pos, len):
    mask = ((1 << len) - 1) << pos
    return s64((u64(x) & ~mask & M64) | ((u64(field) << pos) & mask))


def _insert_input(r):
    length = r.randint(1, 64)
    return {'x': num(r, LMIN, LMAX), 'field': num(r, LMIN, LMAX),
            'pos': r.randint(0, 64 - length), 'len': length}


problem(
    slug='insert-bit-field', title='Insert a Bit Field', difficulty='medium',
    tags=['bit-manipulation'],
    signature='long insertBits(long x, long field, long pos, long len)',
    intro='Write the function `insertBits`, which returns `x` with its `len`-bit field starting at bit `pos` replaced by the low `len` bits of `field`. Every other bit of `x` is unchanged, and any bits of `field` above the low `len` are ignored.',
    details='`len` is between 1 and 64, `pos` is at least 0, and `pos + len` is at most 64. AArch64 register shifts use only the low 6 bits of the shift amount, so shifting by 64 is the same as shifting by 0.',
    hint='Return x with bits pos .. pos+len-1 replaced by field.',
    reference='''
insertBits:
        mov     x4, 64
        sub     x4, x4, x3      // 64 - len
        mov     x5, -1
        lsr     x5, x5, x4      // len one bits
        and     x1, x1, x5      // keep only field's low len bits
        lsl     x5, x5, x2      // the mask, in place
        lsl     x1, x1, x2      // the field, in place
        bic     x0, x0, x5      // clear the old field
        orr     x0, x0, x1      // and put in the new one
        ret
''',
    oracle=_insert,
    edges=[
        ('into-zero', {'x': 0, 'field': 5, 'pos': 4, 'len': 3}),
        ('clear-nibble', {'x': 0xFF, 'field': 0, 'pos': 0, 'len': 4}),
        ('field-too-wide', {'x': 0, 'field': 0xFF, 'pos': 8, 'len': 4}),
        ('whole-word', {'x': -1, 'field': 0, 'pos': 0, 'len': 64}),
        ('replace-nibble', {'x': 0x1234, 'field': 0xA, 'pos': 4, 'len': 4}),
        ('whole-word-ones', {'x': 0, 'field': -1, 'pos': 0, 'len': 64}),
        ('set-sign-bit', {'x': 0, 'field': 1, 'pos': 63, 'len': 1}),
        ('clear-sign-bit', {'x': -1, 'field': 0, 'pos': 63, 'len': 1}),
        ('lowest-bit', {'x': LMIN, 'field': 1, 'pos': 0, 'len': 1}),
        ('field-with-high-bits', {'x': 0, 'field': -2, 'pos': 10, 'len': 5}),
        ('high-half', {'x': 0x1122334455667788, 'field': 0x99AABBCC, 'pos': 32, 'len': 32}),
    ],
    gen=_insert_input,
    mutants=[lambda x, field, pos, len: s64((u64(x) & ~(((1 << len) - 1) << pos) & M64) | (u64(field) << pos & M64)),
             lambda x, field, pos, len: s64(u64(x) | ((u64(field) << pos) & (((1 << len) - 1) << pos))),
             lambda x, field, pos, len: _insert(x, field, pos, len % 64) if len % 64 else x],
)


def _rotl(x, n):
    k = n % 64
    u = u64(x)
    return s64(((u << k) | (u >> (64 - k))) & M64)


problem(
    slug='rotate-left', title='Rotate Left', difficulty='easy', tags=['bit-manipulation'],
    signature='long rotateLeft(long x, long n)',
    intro='Write the function `rotateLeft`, which rotates the 64 bits of `x` left by `n` places: bits shifted out at the top come back in at the bottom. Rotating by 64 is a full turn, so only `n` modulo 64 matters.',
    details='`n` is between 0 and 10⁶.',
    hint='Return x rotated left by n bits.',
    reference='''
rotateLeft:
        neg     x1, x1          // rotating left by n is rotating right by -n
        ror     x0, x0, x1      // the rotation amount is taken modulo 64
        ret
''',
    oracle=_rotl,
    edges=[
        ('one-place', {'x': 1, 'n': 1}),
        ('top-bit-wraps', {'x': LMIN, 'n': 1}),
        ('one-byte', {'x': 0x0123456789ABCDEF, 'n': 8}),
        ('no-rotation', {'x': 5, 'n': 0}),
        ('full-turn', {'x': 5, 'n': 64}),
        ('to-the-top', {'x': 1, 'n': 63}),
        ('minus-two', {'x': -2, 'n': 1}),
        ('past-a-turn', {'x': 0x0123456789ABCDEF, 'n': 65}),
        ('almost-two-turns', {'x': 0x0123456789ABCDEF, 'n': 127}),
        ('half-turn', {'x': 0x0123456789ABCDEF, 'n': 32}),
        ('large-n', {'x': 1, 'n': 1000000}),
    ],
    gen=lambda r: {'x': num(r, LMIN, LMAX), 'n': r.choice([r.randint(0, 63), num(r, 0, 10**6)])},
    mutants=[lambda x, n: s64((u64(x) << (n % 64)) & M64), lambda x, n: _rotl(x, -n),
             lambda x, n: _rotl(x, n) if n < 64 else 0],
)


def _sign_extend(x, bits):
    v = u64(x) & ((1 << bits) - 1)
    return v - (1 << bits) if v >> (bits - 1) else v


problem(
    slug='sign-extend-field', title='Sign-Extend', difficulty='medium',
    tags=['bit-manipulation'],
    signature='long signExtend(long x, long bits)',
    intro="Write the function `signExtend`, which reads the low `bits` bits of `x` as a two's complement number of that width and returns its value as a `long`. The highest of those bits is the sign bit: 0xF5 read as 8 bits is -11. Bits of `x` above the low `bits` are ignored.",
    details='`bits` is between 1 and 64.',
    hint='Return the low `bits` bits of x, sign-extended.',
    reference='''
signExtend:
        mov     x2, 64
        sub     x2, x2, x1      // 64 - bits
        lsl     x0, x0, x2      // the field's sign bit becomes bit 63
        asr     x0, x0, x2      // the arithmetic shift copies it back down
        ret
''',
    oracle=_sign_extend,
    edges=[
        ('byte-minus-one', {'x': 0xFF, 'bits': 8}),
        ('byte-positive', {'x': 0x7F, 'bits': 8}),
        ('byte-minimum', {'x': 0x80, 'bits': 8}),
        ('extra-bits-ignored', {'x': 0x1F5, 'bits': 8}),
        ('whole-word', {'x': 5, 'bits': 64}),
        ('whole-word-negative', {'x': -1, 'bits': 64}),
        ('one-bit-set', {'x': 1, 'bits': 1}),
        ('one-bit-clear', {'x': 0, 'bits': 1}),
        ('one-bit-from-two', {'x': 2, 'bits': 1}),
        ('long-min', {'x': LMIN, 'bits': 64}),
        ('int-min', {'x': 0x80000000, 'bits': 32}),
        ('int-max', {'x': 0x7FFFFFFF, 'bits': 32}),
    ],
    gen=lambda r: {'x': num(r, LMIN, LMAX), 'bits': r.randint(1, 64)},
    mutants=[lambda x, bits: u64(x) & ((1 << bits) - 1) if bits < 64 else x,
             lambda x, bits: _sign_extend(x, max(bits - 1, 1)),
             lambda x, bits: s64(u64(x) & ((1 << bits) - 1))],
)


def _from_gray(g):
    n, u = 0, u64(g)
    while u:
        n ^= u
        u >>= 1
    return s64(n)


def _from_gray_arithmetic(g):
    n = 0
    for _ in range(64):
        n ^= g
        g >>= 1
    return s64(n)


def _from_gray_32(g):
    n = u64(g)
    for shift in (1, 2, 4, 8, 16):
        n ^= n >> shift
    return s64(n)


problem(
    slug='gray-decode', title='Decode a Gray Code', difficulty='medium',
    tags=['bit-manipulation', 'loops'],
    signature='long fromGray(long g)',
    intro='In the binary reflected Gray code, the code for `n` is `n ^ (n >> 1)` (with a logical shift), so consecutive numbers have codes that differ in exactly one bit. Write the function `fromGray`, which undoes that: given a code `g`, it returns the `n` whose code is `g`. Bit `i` of `n` is the exclusive or of bits `i` through 63 of `g`.',
    details='`g` is any 64-bit value, passed as a `long`; treat it as unsigned.',
    hint='Return the n with n ^ (n >> 1) == g.',
    reference='''
fromGray:
        eor     x0, x0, x0, lsr 1   // after these six steps every bit is the
        eor     x0, x0, x0, lsr 2   // xor of itself and all the bits above it
        eor     x0, x0, x0, lsr 4
        eor     x0, x0, x0, lsr 8
        eor     x0, x0, x0, lsr 16
        eor     x0, x0, x0, lsr 32
        ret
''',
    oracle=_from_gray,
    edges=[
        ('zero', {'g': 0}),
        ('one', {'g': 1}),
        ('code-of-two', {'g': 3}),
        ('code-of-three', {'g': 2}),
        ('code-of-four', {'g': 6}),
        ('all-ones', {'g': -1}),
        ('top-bit', {'g': LMIN}),
        ('long-max', {'g': LMAX}),
        ('2-to-32', {'g': 1 << 32}),
        ('alternating', {'g': 0x5555555555555555}),
    ],
    gen=lambda r: {'g': num(r, LMIN, LMAX)},
    mutants=[lambda g: s64(u64(g) ^ (u64(g) >> 1)), _from_gray_arithmetic, _from_gray_32],
)


def _interleave(x, y):
    result = 0
    for i in range(32):
        result |= ((x >> i) & 1) << (2 * i)
        result |= ((y >> i) & 1) << (2 * i + 1)
    return s64(result)


U32 = (1 << 32) - 1
problem(
    slug='interleave-bits', title='Interleave Bits', difficulty='hard',
    tags=['bit-manipulation', 'loops'],
    signature='long interleaveBits(long x, long y)',
    intro='Write the function `interleaveBits`, which merges the bits of two 32-bit numbers into one 64-bit number, alternating between them: bit `i` of `x` becomes bit 2i of the result, and bit `i` of `y` becomes bit 2i + 1. This is the Morton order used to store 2-D grids so that nearby cells stay close in memory.',
    details='`x` and `y` are between 0 and 2³² − 1. The result can have bit 63 set, which makes it negative as a `long`.',
    hint='Return the bits of x and y interleaved (x in the even bits).',
    reference='''
interleaveBits:
        mov     x2, 0           // result
        mov     x3, 0           // i
interleaveLoop:
        lsr     x4, x0, x3
        and     x4, x4, 1       // bit i of x
        lsl     x5, x3, 1       // 2i
        lsl     x4, x4, x5
        orr     x2, x2, x4
        lsr     x4, x1, x3
        and     x4, x4, 1       // bit i of y
        add     x5, x5, 1       // 2i + 1
        lsl     x4, x4, x5
        orr     x2, x2, x4
        add     x3, x3, 1
        cmp     x3, 32
        b.lt    interleaveLoop
        mov     x0, x2
        ret
''',
    oracle=_interleave,
    edges=[
        ('x-one', {'x': 1, 'y': 0}),
        ('y-one', {'x': 0, 'y': 1}),
        ('x-three', {'x': 3, 'y': 0}),
        ('both-three', {'x': 3, 'y': 3}),
        ('zeros', {'x': 0, 'y': 0}),
        ('x-all-ones', {'x': U32, 'y': 0}),
        ('y-all-ones', {'x': 0, 'y': U32}),
        ('both-all-ones', {'x': U32, 'y': U32}),
        ('x-top', {'x': 1 << 31, 'y': 0}),
        ('y-top', {'x': 0, 'y': 1 << 31}),
    ],
    gen=lambda r: {'x': num(r, 0, U32), 'y': num(r, 0, U32)},
    mutants=[lambda x, y: _interleave(y, x), lambda x, y: _interleave(x & 0xFFFF, y & 0xFFFF),
             lambda x, y: s64((y << 32) | x)],
)


def _next_same_popcount(x):
    low = x & -x
    ones, i = 0, low.bit_length() - 1
    while (x >> i) & 1:
        ones += 1
        i += 1
    y = (x | (1 << i)) & ~((1 << i) - 1)
    return y | ((1 << (ones - 1)) - 1)


for _x in range(1, 2000):   # check the oracle against a brute-force search
    _y = _x + 1
    while bin(_y).count('1') != bin(_x).count('1'):
        _y += 1
    assert _next_same_popcount(_x) == _y, _x


def _nsp_input(r):
    while True:
        x = r.choice([num(r, 1, LMAX), _shifted(r) & LMAX, r.getrandbits(r.randint(1, 20)) | 1])
        if x > 0 and _next_same_popcount(x) <= LMAX:
            return {'x': x}


problem(
    slug='next-same-popcount', title='Next Number with the Same 1 Bits', difficulty='hard',
    tags=['bit-manipulation'],
    signature='long nextSamePopcount(long x)',
    intro="Write the function `nextSamePopcount`, which returns the smallest number greater than `x` that has the same number of 1 bits. For 6 (110 in binary) that is 9 (1001). One way: find the lowest block of consecutive 1 bits, move its top bit up one place, and move the rest of the block down to bit 0.",
    details='`x` is positive, and the answer is guaranteed to be at most `LONG_MAX`.',
    hint='Return the next larger number with as many 1 bits as x.',
    reference='''
nextSamePopcount:
        neg     x1, x0
        and     x1, x1, x0      // c = the lowest 1 bit of x
        add     x2, x0, x1      // r = x + c: the block's top bit moves up
        eor     x3, x2, x0      // the bits that changed: the block plus one
        lsr     x3, x3, 2
        udiv    x3, x3, x1      // shift them down to bit 0
        orr     x0, x3, x2
        ret
''',
    oracle=_next_same_popcount,
    edges=[
        ('one', {'x': 1}),
        ('three', {'x': 3}),
        ('five', {'x': 5}),
        ('six', {'x': 6}),
        ('seven', {'x': 7}),
        ('fourteen', {'x': 0b1110}),
        ('2-to-61', {'x': 1 << 61}),
        ('62-ones', {'x': (1 << 62) - 1}),
        ('block-in-middle', {'x': 0b0111100000}),
        ('high-and-low', {'x': (1 << 50) | 1}),
        ('2-to-32-block', {'x': 0xFFFFFFFF}),
    ],
    gen=_nsp_input,
    mutants=[lambda x: x + (x & -x), lambda x: x + 1,
             lambda x: (((x + (x & -x)) ^ x) >> 1) // (x & -x) | (x + (x & -x))],
)
