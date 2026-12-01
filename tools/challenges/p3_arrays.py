"""Array traversal: functions that read an array of longs and return a value.

Several tests pass an array with more elements than `n`. The extra elements
belong to the caller, so a loop that reads one element too many gets a
different answer.
"""
from collections import Counter

from framework import LMAX, LMIN, array, num, problem, s32, s64, u64

TAIL_NOTE = '`arr` points to at least `n` elements; use only the first `n`.'


def _with_tail(r, values, lo, hi):
    if r.random() < 0.25:
        return values + array(r, r.randint(1, 3), lo, hi)
    return values


def _length(r, most):
    return r.choice([r.randint(0, 8), r.randint(0, most), most])


def _values(r, n, lo, hi):
    """n values, sometimes drawn from a small pool so that some repeat."""
    if r.random() < 0.4:
        pool = array(r, r.randint(1, 4), lo, hi)
        return [r.choice(pool) for _ in range(n)]
    if r.random() < 0.5:
        return array(r, n, max(lo, -20), min(hi, 20))
    return array(r, n, lo, hi)


E54 = 1 << 54


def _sum_input(r):
    n = _length(r, 250)
    return {'arr': _with_tail(r, _values(r, n, -E54, E54), -E54, E54), 'n': n}


problem(
    slug='array-sum', title='Sum of an Array', difficulty='easy', tags=['arrays', 'loops'],
    signature='long arraySum(const long *arr, long n)',
    intro='Write the function `arraySum`, which returns the sum of the first `n` elements of an array of `long`s.',
    details=f'`n` is between 0 and 250; the sum of no elements is 0. {TAIL_NOTE} Each element is between -2⁵⁴ and 2⁵⁴, so the sum fits in a `long`.',
    hint='Return arr[0] + ... + arr[n-1].',
    reference='''
arraySum:
        mov     x2, 0           // sum
sumLoop:
        cbz     x1, sumDone
        ldr     x3, [x0], 8     // x3 = *arr++
        add     x2, x2, x3
        sub     x1, x1, 1
        b       sumLoop
sumDone:
        mov     x0, x2
        ret
''',
    oracle=lambda arr, n: sum(arr[:n]),
    edges=[
        ('four', {'arr': [1, 2, 3, 4], 'n': 4}),
        ('empty', {'arr': [], 'n': 0}),
        ('mixed-signs', {'arr': [-5, 5, -7], 'n': 3}),
        ('single', {'arr': [42], 'n': 1}),
        ('only-first-n', {'arr': [10, 20, 30, 99], 'n': 3}),
        ('n-zero-with-elements', {'arr': [5, 6], 'n': 0}),
        ('largest', {'arr': [E54] * 250, 'n': 250}),
        ('smallest', {'arr': [-E54] * 250, 'n': 250}),
        ('past-32-bits', {'arr': [1 << 32] * 3, 'n': 3}),
        ('cancelling', {'arr': [E54, -E54, 1], 'n': 3}),
    ],
    gen=_sum_input,
    mutants=[lambda arr, n: sum(arr[:n + 1]), lambda arr, n: sum(arr[1:n]),
             lambda arr, n: s32(sum(arr[:n]))],
)


def _min_index_input(r):
    n = max(1, _length(r, 200))
    return {'arr': _with_tail(r, _values(r, n, LMIN, LMAX), LMIN, -1), 'n': n}


def _last_min_index(arr, n):
    smallest = min(arr[:n])
    return max(i for i in range(n) if arr[i] == smallest)


problem(
    slug='min-index', title='Index of the Minimum', difficulty='easy',
    tags=['arrays', 'loops'],
    signature='long minIndex(const long *arr, long n)',
    intro='Write the function `minIndex`, which returns the index of the smallest of the first `n` elements of `arr`. If the smallest value occurs more than once, return the index of its **first** occurrence.',
    details=f'`n` is between 1 and 200. {TAIL_NOTE} Elements are signed `long`s.',
    hint='Return the index of the first smallest element.',
    reference='''
minIndex:
        ldr     x2, [x0]        // smallest so far: arr[0]
        mov     x3, 0           // its index
        mov     x4, 1           // i
minLoop:
        cmp     x4, x1
        b.ge    minDone
        ldr     x5, [x0, x4, lsl 3]
        cmp     x5, x2
        b.ge    minNext         // not strictly smaller: keep the first
        mov     x2, x5
        mov     x3, x4
minNext:
        add     x4, x4, 1
        b       minLoop
minDone:
        mov     x0, x3
        ret
''',
    oracle=lambda arr, n: arr.index(min(arr[:n])),
    edges=[
        ('middle', {'arr': [3, 1, 2], 'n': 3}),
        ('single', {'arr': [5], 'n': 1}),
        ('first-of-repeats', {'arr': [2, 1, 1, 3], 'n': 4}),
        ('negatives', {'arr': [-1, 5, -9, -9], 'n': 4}),
        ('smaller-after-n', {'arr': [7, 8, 9, 1], 'n': 3}),
        ('extremes', {'arr': [LMAX, LMIN], 'n': 2}),
        ('signed-compare', {'arr': [0, -1], 'n': 2}),
        ('all-equal', {'arr': [4, 4, 4, 4], 'n': 4}),
        ('last', {'arr': [9, 8, 7, 6, 5], 'n': 5}),
        ('first', {'arr': [-100, 0, 100], 'n': 3}),
    ],
    gen=_min_index_input,
    mutants=[_last_min_index, lambda arr, n: min(range(n), key=lambda i: (u64(arr[i]), i)),
             lambda arr, n: arr.index(min(arr[:n + 1]))],
)


def _count_input(r):
    n = _length(r, 200)
    values = _values(r, n, LMIN, LMAX)
    value = r.choice(values) if values and r.random() < 0.8 else num(r, LMIN, LMAX)
    if r.random() < 0.2:
        values = [v if r.random() < 0.5 else s64((u64(value) & 0xFFFFFFFF) | (num(r, 1, 0xFFFF) << 32)) for v in values]
    return {'arr': _with_tail(r, values, value, value), 'n': n, 'value': value}


problem(
    slug='count-value', title='Count Occurrences', difficulty='easy', tags=['arrays', 'loops'],
    signature='long countValue(const long *arr, long n, long value)',
    intro='Write the function `countValue`, which returns how many of the first `n` elements of `arr` are equal to `value`.',
    details=f'`n` is between 0 and 200. {TAIL_NOTE}',
    hint='Return how many of arr[0..n-1] equal value.',
    reference='''
countValue:
        mov     x3, 0           // count
countLoop:
        cbz     x1, countDone
        ldr     x4, [x0], 8
        cmp     x4, x2
        cinc    x3, x3, eq      // count += (element == value)
        sub     x1, x1, 1
        b       countLoop
countDone:
        mov     x0, x3
        ret
''',
    oracle=lambda arr, n, value: arr[:n].count(value),
    edges=[
        ('three-ones', {'arr': [1, 2, 1, 3, 1], 'n': 5, 'value': 1}),
        ('empty', {'arr': [], 'n': 0, 'value': 5}),
        ('none', {'arr': [4, 4], 'n': 2, 'value': 5}),
        ('negative', {'arr': [-1, -1, 0], 'n': 3, 'value': -1}),
        ('not-past-n', {'arr': [7, 7, 7, 7], 'n': 3, 'value': 7}),
        ('high-bits-differ', {'arr': [(1 << 32) + 5, 5], 'n': 2, 'value': 5}),
        ('all', {'arr': [LMIN] * 10, 'n': 10, 'value': LMIN}),
        ('last-only', {'arr': [1, 2, 3, 4, 9], 'n': 5, 'value': 9}),
    ],
    gen=_count_input,
    mutants=[lambda arr, n, value: sum(1 for v in arr[:n] if s32(v) == s32(value)),
             lambda arr, n, value: arr[:n + 1].count(value),
             lambda arr, n, value: n - arr[:n].count(value)],
)


def _sorted_input(r):
    n = _length(r, 200)
    values = sorted(_values(r, n, LMIN, LMAX))
    if n >= 2 and r.random() < 0.5:
        i = r.randrange(n - 1)
        values[i], values[i + 1] = values[i + 1], values[i]
    return {'arr': _with_tail(r, values, LMIN, LMAX), 'n': n}


def _is_sorted(arr, n, key=lambda v: v, strict=False):
    a = [key(v) for v in arr[:n]]
    return int(all(x < y if strict else x <= y for x, y in zip(a, a[1:])))


problem(
    slug='is-sorted', title='Is It Sorted?', difficulty='easy',
    tags=['arrays', 'loops', 'comparisons'],
    signature='int isSorted(const long *arr, long n)',
    intro='Write the function `isSorted`, which returns 1 if the first `n` elements of `arr` are in nondecreasing order (each one is at least the one before it; equal neighbours are fine) and 0 otherwise.',
    details=f'`n` is between 0 and 200. Fewer than two elements are always sorted. {TAIL_NOTE} Compare the elements as signed numbers.',
    hint='Return 1 if arr[0..n-1] is nondecreasing, else 0.',
    reference='''
isSorted:
        mov     x2, 1           // i
sortedLoop:
        cmp     x2, x1
        b.ge    sortedYes
        sub     x3, x2, 1
        ldr     x4, [x0, x3, lsl 3]     // arr[i - 1]
        ldr     x5, [x0, x2, lsl 3]     // arr[i]
        cmp     x4, x5
        b.gt    sortedNo
        add     x2, x2, 1
        b       sortedLoop
sortedYes:
        mov     w0, 1
        ret
sortedNo:
        mov     w0, 0
        ret
''',
    oracle=_is_sorted,
    edges=[
        ('with-repeat', {'arr': [1, 2, 2, 3], 'n': 4}),
        ('descending-pair', {'arr': [3, 1], 'n': 2}),
        ('empty', {'arr': [], 'n': 0}),
        ('single', {'arr': [5], 'n': 1}),
        ('smaller-after-n', {'arr': [1, 2, 3, 0], 'n': 3}),
        ('signed-range', {'arr': [-5, -1, 0, LMAX], 'n': 4}),
        ('extremes', {'arr': [LMIN, -1], 'n': 2}),
        ('minus-one-then-zero', {'arr': [-1, 0], 'n': 2}),
        ('all-equal', {'arr': [1, 1, 1], 'n': 3}),
        ('last-pair-wrong', {'arr': [1, 3, 2], 'n': 3}),
        ('first-pair-wrong', {'arr': [2, 1, 3, 4], 'n': 4}),
    ],
    gen=_sorted_input,
    mutants=[lambda arr, n: _is_sorted(arr, n, strict=True), lambda arr, n: _is_sorted(arr, n, key=u64),
             lambda arr, n: _is_sorted(arr, min(n + 1, len(arr)))],
)


def _search_input(r):
    n = _length(r, 256)
    values = sorted(set(_values(r, n * 2 + 4, LMIN, LMAX)))
    values = sorted(r.sample(values, min(n, len(values))))
    n = len(values)
    if values and r.random() < 0.6:
        value = r.choice(values)
    else:
        value = num(r, LMIN, LMAX)
    tail = r.random() < 0.15 and n < 256
    arr = values + ([value] if tail and value not in values else [])
    return {'arr': arr, 'n': n, 'value': value}


def _search(arr, n, value):
    return arr.index(value) if value in arr[:n] else -1


def _insertion_point(arr, n, value):
    if value in arr[:n]:
        return arr.index(value)
    return sum(1 for v in arr[:n] if v < value)


BIG = [i * 7 - 900 for i in range(256)]
problem(
    slug='binary-search', title='Binary Search', difficulty='medium',
    tags=['arrays', 'binary-search'],
    signature='long binarySearch(const long *arr, long n, long value)',
    intro='Write the function `binarySearch`, which returns the index of `value` among the first `n` elements of `arr`, or -1 if it is not there. Those elements are in strictly increasing order, so use binary search: compare `value` with the middle element and continue in the half that can contain it. The instruction limit is too small to look at every element of the longest arrays.',
    details=f'`n` is between 0 and 256. {TAIL_NOTE}',
    hint='Return the index of value in arr[0..n-1], or -1.',
    reference='''
binarySearch:
        mov     x3, 0           // lo
        sub     x4, x1, 1       // hi
searchLoop:
        cmp     x3, x4
        b.gt    searchMissing   // empty range
        add     x5, x3, x4
        asr     x5, x5, 1       // mid = (lo + hi) / 2
        ldr     x6, [x0, x5, lsl 3]
        cmp     x6, x2
        b.eq    searchFound
        b.lt    searchRight
        sub     x4, x5, 1       // arr[mid] > value: hi = mid - 1
        b       searchLoop
searchRight:
        add     x3, x5, 1       // arr[mid] < value: lo = mid + 1
        b       searchLoop
searchFound:
        mov     x0, x5
        ret
searchMissing:
        mov     x0, -1
        ret
''',
    oracle=_search,
    edges=[
        ('found', {'arr': [1, 3, 5, 7, 9], 'n': 5, 'value': 7}),
        ('missing', {'arr': [1, 3, 5, 7, 9], 'n': 5, 'value': 4}),
        ('empty', {'arr': [], 'n': 0, 'value': 1}),
        ('single', {'arr': [2], 'n': 1, 'value': 2}),
        ('first', {'arr': [-10, -5, 0, 5], 'n': 4, 'value': -10}),
        ('last', {'arr': [-10, -5, 0, 5], 'n': 4, 'value': 5}),
        ('past-the-end', {'arr': [1, 2, 3, 4], 'n': 3, 'value': 4}),
        ('above-all', {'arr': [1, 2, 3], 'n': 3, 'value': 100}),
        ('below-all', {'arr': [1, 2, 3], 'n': 3, 'value': -100}),
        ('extremes', {'arr': [LMIN, 0, LMAX], 'n': 3, 'value': LMAX}),
        ('long-first', {'arr': BIG, 'n': 256, 'value': BIG[0]}),
        ('long-last', {'arr': BIG, 'n': 256, 'value': BIG[-1]}),
        ('long-missing', {'arr': BIG, 'n': 256, 'value': 1}),
    ],
    gen=_search_input,
    mutants=[lambda arr, n, value: _search(arr, n - 1, value), _insertion_point,
             lambda arr, n, value: _search(arr, n + 1, value)],
)


def _second(arr, n):
    top = max(arr[:n])
    return max(v for v in arr[:n] if v < top)


def _second_input(r):
    n = r.choice([r.randint(2, 8), r.randint(2, 150)])
    while True:
        values = _values(r, n, LMIN, LMAX)
        if len(set(values)) >= 2:
            break
    return {'arr': _with_tail(r, values, 0, LMAX), 'n': n}


problem(
    slug='second-largest', title='Second Largest', difficulty='medium',
    tags=['arrays', 'loops', 'comparisons'],
    signature='long secondLargest(const long *arr, long n)',
    intro='Write the function `secondLargest`, which returns the largest value among the first `n` elements of `arr` that is strictly smaller than their maximum. Repeats of the maximum do not count: the second largest of 5, 5, 3 is 3.',
    details=f'`n` is between 2 and 150, and those elements hold at least two different values. {TAIL_NOTE} Elements are signed `long`s.',
    hint='Return the largest value below the maximum.',
    reference='''
secondLargest:
        ldr     x2, [x0]        // largest so far
        mov     x3, 1
        lsl     x3, x3, 63      // second so far: LONG_MIN
        mov     x4, 1           // i
secondLoop:
        cmp     x4, x1
        b.ge    secondDone
        ldr     x5, [x0, x4, lsl 3]
        cmp     x5, x2
        b.le    secondNotLarger
        mov     x3, x2          // a new largest: the old one is second
        mov     x2, x5
        b       secondNext
secondNotLarger:
        b.eq    secondNext      // equal to the largest: ignore it
        cmp     x5, x3
        csel    x3, x5, x3, gt
secondNext:
        add     x4, x4, 1
        b       secondLoop
secondDone:
        mov     x0, x3
        ret
''',
    oracle=_second,
    edges=[
        ('middle', {'arr': [3, 5, 1], 'n': 3}),
        ('repeated-max', {'arr': [5, 5, 3], 'n': 3}),
        ('negatives', {'arr': [-1, -2], 'n': 2}),
        ('repeated-max-later', {'arr': [1, 2, 2, 2], 'n': 4}),
        ('long-min', {'arr': [LMIN, 0], 'n': 2}),
        ('all-negative', {'arr': [-5, -3, -3, -9], 'n': 4}),
        ('max-first', {'arr': [9, 1, 8, 2], 'n': 4}),
        ('max-last', {'arr': [1, 8, 2, 9], 'n': 4}),
        ('larger-after-n', {'arr': [1, 2, 3, 100], 'n': 3}),
        ('only-two-values', {'arr': [9, 9, 9, 1], 'n': 4}),
        ('signed-compare', {'arr': [-1, 1, 0], 'n': 3}),
    ],
    gen=_second_input,
    mutants=[lambda arr, n: sorted(arr[:n])[-2], lambda arr, n: max([0] + [v for v in arr[:n] if v < max(arr[:n])]),
             lambda arr, n: s64(max(u64(v) for v in arr[:n] if u64(v) < max(map(u64, arr[:n]))))],
)

E50 = 1 << 50


def _max_subarray(arr, n):
    prefix = [0]
    for v in arr[:n]:
        prefix.append(prefix[-1] + v)
    return max(prefix[j] - prefix[i] for i in range(n) for j in range(i + 1, n + 1))


def _subarray_input(r):
    n = max(1, _length(r, 150))
    return {'arr': _with_tail(r, _values(r, n, -E50, E50), E50, E50), 'n': n}


problem(
    slug='maximum-subarray', title='Maximum Subarray Sum', difficulty='medium',
    tags=['arrays', 'loops'],
    signature='long maxSubarraySum(const long *arr, long n)',
    intro="Write the function `maxSubarraySum`, which returns the largest sum of a run of one or more consecutive elements among the first `n` elements of `arr`. For [-2, 1, -3, 4, -1, 2, 1, -5, 4] the best run is 4, -1, 2, 1, with sum 6. The run cannot be empty, so when every element is negative the answer is the largest element. One pass is enough: the best run that ends at element `i` either extends the best run ending at `i - 1` or starts afresh at `i` (Kadane's algorithm).",
    details=f'`n` is between 1 and 150. {TAIL_NOTE} Each element is between -2⁵⁰ and 2⁵⁰.',
    hint='Return the largest sum of a non-empty run of elements.',
    reference='''
maxSubarraySum:
        ldr     x2, [x0]        // best so far
        mov     x3, x2          // best run ending here
        mov     x4, 1           // i
kadaneLoop:
        cmp     x4, x1
        b.ge    kadaneDone
        ldr     x5, [x0, x4, lsl 3]
        add     x6, x3, x5      // extend the run
        cmp     x6, x5
        csel    x3, x6, x5, gt  // or start again at this element
        cmp     x3, x2
        csel    x2, x3, x2, gt
        add     x4, x4, 1
        b       kadaneLoop
kadaneDone:
        mov     x0, x2
        ret
''',
    oracle=_max_subarray,
    edges=[
        ('classic', {'arr': [-2, 1, -3, 4, -1, 2, 1, -5, 4], 'n': 9}),
        ('all-negative', {'arr': [-3, -1, -2], 'n': 3}),
        ('single', {'arr': [5], 'n': 1}),
        ('all-positive', {'arr': [1, 2, 3], 'n': 3}),
        ('dip-in-middle', {'arr': [2, -1, 2], 'n': 3}),
        ('single-negative', {'arr': [-5], 'n': 1}),
        ('zeros', {'arr': [0, 0], 'n': 2}),
        ('big-run-after-n', {'arr': [-1, -2, 1000], 'n': 2}),
        ('large', {'arr': [E50, -1, E50, -E50, E50], 'n': 5}),
        ('alternating', {'arr': [3, -4, 5, -6, 7, -8], 'n': 6}),
    ],
    gen=_subarray_input,
    mutants=[lambda arr, n: max(0, _max_subarray(arr, n)), lambda arr, n: max(arr[:n]),
             lambda arr, n: sum(arr[:n])],
)

E26 = 1 << 26


def _dot_input(r):
    n = _length(r, 250)
    return {'a': _with_tail(r, array(r, n, -E26, E26), -E26, E26),
            'b': _with_tail(r, array(r, n, -E26, E26), -E26, E26), 'n': n}


problem(
    slug='dot-product', title='Dot Product', difficulty='easy', tags=['arrays', 'loops'],
    signature='long dotProduct(const long *a, const long *b, long n)',
    intro='Write the function `dotProduct`, which returns a[0]·b[0] + a[1]·b[1] + … + a[n−1]·b[n−1].',
    details='`n` is between 0 and 250. `a` and `b` each point to at least `n` elements; use only the first `n` of each. Every element is between -2²⁶ and 2²⁶, so the result fits in a `long`.',
    hint='Return the sum of a[i] * b[i].',
    reference='''
dotProduct:
        mov     x3, 0           // sum
dotLoop:
        cbz     x2, dotDone
        ldr     x4, [x0], 8     // *a++
        ldr     x5, [x1], 8     // *b++
        madd    x3, x4, x5, x3  // sum += a[i] * b[i]
        sub     x2, x2, 1
        b       dotLoop
dotDone:
        mov     x0, x3
        ret
''',
    oracle=lambda a, b, n: sum(x * y for x, y in zip(a[:n], b[:n])),
    edges=[
        ('three', {'a': [1, 2, 3], 'b': [4, 5, 6], 'n': 3}),
        ('empty', {'a': [], 'b': [], 'n': 0}),
        ('signs', {'a': [-1, 2], 'b': [3, -4], 'n': 2}),
        ('single', {'a': [7], 'b': [6], 'n': 1}),
        ('only-first-n', {'a': [1, 1, 9], 'b': [1, 1, 9], 'n': 2}),
        ('largest', {'a': [E26] * 250, 'b': [E26] * 250, 'n': 250}),
        ('most-negative', {'a': [E26] * 250, 'b': [-E26] * 250, 'n': 250}),
        ('past-32-bits', {'a': [1 << 20, 3], 'b': [1 << 20, 0], 'n': 2}),
    ],
    gen=_dot_input,
    mutants=[lambda a, b, n: sum(a[:n]) * sum(b[:n]), lambda a, b, n: sum(x * x for x in a[:n]),
             lambda a, b, n: sum(x * y for x, y in zip(a[:n + 1], b[:n + 1]))],
)


def _inversions_input(r):
    n = r.choice([r.randint(0, 8), r.randint(0, 32), 32])
    return {'arr': _with_tail(r, _values(r, n, LMIN, LMAX), LMIN, LMAX), 'n': n}


def _inversions(arr, n, test=lambda x, y: x > y):
    return sum(1 for i in range(n) for j in range(i + 1, n) if test(arr[i], arr[j]))


problem(
    slug='count-inversions', title='Count Inversions', difficulty='medium',
    tags=['arrays', 'loops'],
    signature='long countInversions(const long *arr, long n)',
    intro='Write the function `countInversions`, which counts the pairs of positions `i < j` among the first `n` elements of `arr` with `arr[i] > arr[j]`: the pairs that are out of order. A sorted array has none; equal elements are not out of order.',
    details=f'`n` is between 0 and 32. {TAIL_NOTE} Compare elements as signed numbers. Checking every pair with two nested loops is fast enough.',
    hint='Return the number of pairs i < j with arr[i] > arr[j].',
    reference='''
countInversions:
        mov     x2, 0           // count
        mov     x3, 0           // i
inversionOuter:
        cmp     x3, x1
        b.ge    inversionDone
        ldr     x4, [x0, x3, lsl 3]     // arr[i]
        add     x5, x3, 1               // j
inversionInner:
        cmp     x5, x1
        b.ge    inversionNextI
        ldr     x6, [x0, x5, lsl 3]     // arr[j]
        cmp     x4, x6
        cinc    x2, x2, gt              // count += (arr[i] > arr[j])
        add     x5, x5, 1
        b       inversionInner
inversionNextI:
        add     x3, x3, 1
        b       inversionOuter
inversionDone:
        mov     x0, x2
        ret
''',
    oracle=_inversions,
    edges=[
        ('three', {'arr': [2, 4, 1, 3, 5], 'n': 5}),
        ('sorted', {'arr': [1, 2, 3], 'n': 3}),
        ('reversed', {'arr': [3, 2, 1], 'n': 3}),
        ('empty', {'arr': [], 'n': 0}),
        ('with-repeats', {'arr': [2, 2, 1], 'n': 3}),
        ('all-equal', {'arr': [5, 5, 5, 5], 'n': 4}),
        ('signed', {'arr': [-1, 0, 1], 'n': 3}),
        ('extremes', {'arr': [LMAX, LMIN], 'n': 2}),
        ('reversed-32', {'arr': list(range(32, 0, -1)), 'n': 32}),
        ('smaller-after-n', {'arr': [1, 2, 3, -5], 'n': 3}),
    ],
    gen=_inversions_input,
    mutants=[lambda arr, n: _inversions(arr, n, lambda x, y: x >= y),
             lambda arr, n: _inversions(arr, n, lambda x, y: u64(x) > u64(y)),
             lambda arr, n: sum(1 for i in range(n - 1) if arr[i] > arr[i + 1])],
)


def _longest_run(arr, n, final=True, key=lambda v: v):
    best = run = 0
    for i in range(n):
        if i and key(arr[i]) == key(arr[i - 1]):
            run += 1
        else:
            if not final:
                best = max(best, run)
            run = 1
        if final:
            best = max(best, run)
    return best


def _run_input(r):
    n = _length(r, 200)
    pool = array(r, r.randint(1, 3), LMIN, LMAX)
    values = []
    while len(values) < n:
        values += [r.choice(pool)] * r.randint(1, 6)
    return {'arr': _with_tail(r, values[:n], LMIN, LMAX), 'n': n}


problem(
    slug='longest-run', title='Longest Run', difficulty='medium', tags=['arrays', 'loops'],
    signature='long longestRun(const long *arr, long n)',
    intro='Write the function `longestRun`, which returns the length of the longest block of consecutive equal elements among the first `n` elements of `arr`. In 1, 1, 2, 2, 2, 3 the longest block is the three 2s.',
    details=f'`n` is between 0 and 200; with no elements the answer is 0. {TAIL_NOTE}',
    hint='Return the length of the longest block of equal neighbours.',
    reference='''
longestRun:
        cbz     x1, runEmpty
        mov     x2, 1           // longest so far
        mov     x3, 1           // length of the current block
        ldr     x4, [x0]        // the current block's value
        mov     x5, 1           // i
runLoop:
        cmp     x5, x1
        b.ge    runDone
        ldr     x6, [x0, x5, lsl 3]
        cmp     x6, x4
        b.ne    runReset
        add     x3, x3, 1       // the block grows
        b       runBest
runReset:
        mov     x3, 1           // a new block starts
        mov     x4, x6
runBest:
        cmp     x3, x2
        csel    x2, x3, x2, gt
        add     x5, x5, 1
        b       runLoop
runDone:
        mov     x0, x2
        ret
runEmpty:
        mov     x0, 0
        ret
''',
    oracle=_longest_run,
    edges=[
        ('middle', {'arr': [1, 1, 2, 2, 2, 3], 'n': 6}),
        ('empty', {'arr': [], 'n': 0}),
        ('single', {'arr': [5], 'n': 1}),
        ('no-repeats', {'arr': [1, 2, 3], 'n': 3}),
        ('longest-at-end', {'arr': [4, 4, 1, 1, 1, 1], 'n': 6}),
        ('all-equal', {'arr': [9, 9, 9, 9, 9], 'n': 5}),
        ('longest-first', {'arr': [7, 7, 7, 1, 2], 'n': 5}),
        ('not-past-n', {'arr': [7, 7, 7, 7], 'n': 2}),
        ('high-bits-differ', {'arr': [1, (1 << 32) + 1, 1], 'n': 3}),
        ('alternating', {'arr': [0, 1, 0, 1, 0, 1], 'n': 6}),
    ],
    gen=_run_input,
    mutants=[lambda arr, n: _longest_run(arr, n, final=False),
             lambda arr, n: _longest_run(arr, n, key=s32), lambda arr, n: _longest_run(arr, min(n + 1, len(arr)))],
)


def _majority_input(r):
    n = r.choice([r.randint(1, 9), r.randint(1, 200)])
    value = num(r, LMIN, LMAX)
    count = r.randint(n // 2 + 1, n)
    others = [num(r, LMIN, LMAX) if r.random() < 0.5 else num(r, -9, 9) for _ in range(n - count)]
    values = [value] * count + [v for v in others]
    r.shuffle(values)
    return {'arr': values, 'n': n}


problem(
    slug='majority-element', title='Majority Element', difficulty='medium',
    tags=['arrays', 'loops'],
    signature='long majorityElement(const long *arr, long n)',
    intro="Write the function `majorityElement`, which returns the value that fills more than half of the first `n` elements of `arr`. One pass is enough (the Boyer–Moore vote): keep a candidate and a count; an element equal to the candidate adds one, any other subtracts one, and when the count is 0 the next element becomes the candidate.",
    details='`n` is between 1 and 200, and some value is guaranteed to occur more than n / 2 times.',
    hint='Return the value that occurs more than n/2 times.',
    reference='''
majorityElement:
        mov     x2, 0           // candidate
        mov     x3, 0           // votes
        mov     x4, 0           // i
voteLoop:
        cmp     x4, x1
        b.ge    voteDone
        ldr     x5, [x0, x4, lsl 3]
        cbnz    x3, voteCompare
        mov     x2, x5          // no votes left: a new candidate
voteCompare:
        cmp     x5, x2
        b.eq    voteFor
        sub     x3, x3, 1
        b       voteNext
voteFor:
        add     x3, x3, 1
voteNext:
        add     x4, x4, 1
        b       voteLoop
voteDone:
        mov     x0, x2
        ret
''',
    oracle=lambda arr, n: Counter(arr[:n]).most_common(1)[0][0],
    edges=[
        ('three', {'arr': [3, 3, 4], 'n': 3}),
        ('single', {'arr': [1], 'n': 1}),
        ('alternating', {'arr': [2, 1, 2, 1, 2], 'n': 5}),
        ('negative', {'arr': [-7, -7, 5, -7], 'n': 4}),
        ('late-majority', {'arr': [1, 9, 1, 9, 9], 'n': 5}),
        ('all-same', {'arr': [LMIN] * 6, 'n': 6}),
        ('majority-at-end', {'arr': [1, 2, 3, 4, 4, 4, 4, 4, 4], 'n': 9}),
        ('majority-at-start', {'arr': [5, 5, 5, 1, 2], 'n': 5}),
    ],
    gen=_majority_input,
    mutants=[lambda arr, n: arr[0], lambda arr, n: arr[n // 2], lambda arr, n: arr[n - 1]],
)


def _distinct_input(r):
    n = _length(r, 200)
    return {'arr': _with_tail(r, sorted(_values(r, n, LMIN, LMAX)), LMIN, LMAX), 'n': n}


problem(
    slug='count-distinct-sorted', title='Distinct Values in a Sorted Array', difficulty='easy',
    tags=['arrays', 'loops'],
    signature='long countDistinct(const long *arr, long n)',
    intro='Write the function `countDistinct`, which returns how many different values occur among the first `n` elements of `arr`. Those elements are in nondecreasing order, so equal values are next to each other.',
    details=f'`n` is between 0 and 200; with no elements the answer is 0. {TAIL_NOTE}',
    hint='Return the number of different values in sorted arr[0..n-1].',
    reference='''
countDistinct:
        cbz     x1, distinctDone    // no elements: x0 = ... set below
        mov     x2, 1               // the first element is always new
        mov     x3, 1               // i
distinctLoop:
        cmp     x3, x1
        b.ge    distinctReturn
        sub     x4, x3, 1
        ldr     x5, [x0, x4, lsl 3]
        ldr     x6, [x0, x3, lsl 3]
        cmp     x5, x6
        cinc    x2, x2, ne          // a change of value: one more distinct
        add     x3, x3, 1
        b       distinctLoop
distinctReturn:
        mov     x0, x2
        ret
distinctDone:
        mov     x0, 0
        ret
''',
    oracle=lambda arr, n: len(set(arr[:n])),
    edges=[
        ('three', {'arr': [1, 1, 2, 3, 3], 'n': 5}),
        ('empty', {'arr': [], 'n': 0}),
        ('single', {'arr': [4], 'n': 1}),
        ('all-equal', {'arr': [-1, -1, -1], 'n': 3}),
        ('all-different', {'arr': [1, 2, 3, 4], 'n': 4}),
        ('not-past-n', {'arr': [5, 5, 6], 'n': 2}),
        ('extremes', {'arr': [LMIN, LMIN, LMAX], 'n': 3}),
        ('empty-with-elements', {'arr': [1, 2], 'n': 0}),
    ],
    gen=_distinct_input,
    mutants=[lambda arr, n: max(0, len(set(arr[:n])) - 1), lambda arr, n: len(set(arr[:n])) or 1,
             lambda arr, n: len(set(arr[:n + 1]))],
)

E61 = 1 << 61


def _pair_sum(arr, n, target, same=False):
    a = arr[:n]
    return int(any(a[i] + a[j] == target for i in range(n) for j in range(i if same else i + 1, n)))


def _pair_input(r):
    n = _length(r, 200)
    values = sorted(_values(r, n, -E61, E61))
    choice = r.random()
    if n >= 2 and choice < 0.4:
        i, j = r.sample(range(n), 2)
        target = values[i] + values[j]
    elif n and choice < 0.55:
        target = 2 * r.choice(values)
    else:
        target = num(r, -2 * E61, 2 * E61)
        if r.random() < 0.5 and n >= 2:
            target = values[0] + values[-1] + r.choice([-1, 1])
    return {'arr': values, 'n': n, 'target': target}


problem(
    slug='pair-with-sum', title='Pair with a Given Sum', difficulty='medium',
    tags=['arrays', 'loops'],
    signature='int hasPairSum(const long *arr, long n, long target)',
    intro='Write the function `hasPairSum`, which returns 1 if two elements at **different** positions among the first `n` elements of `arr` add up to `target`, and 0 otherwise. The elements are in nondecreasing order, which allows one pass from both ends: if the two current elements add up to less than `target`, move the left one right; if more, move the right one left.',
    details='`n` is between 0 and 200. Each element is between -2⁶¹ and 2⁶¹, and `target` between -2⁶² and 2⁶².',
    hint='Return 1 if arr[i] + arr[j] == target for some i != j.',
    reference='''
hasPairSum:
        mov     x3, 0           // i, from the left
        sub     x4, x1, 1       // j, from the right
pairLoop:
        cmp     x3, x4
        b.ge    pairNo          // the two ends met: no pair
        ldr     x5, [x0, x3, lsl 3]
        ldr     x6, [x0, x4, lsl 3]
        add     x7, x5, x6
        cmp     x7, x2
        b.eq    pairYes
        b.lt    pairLeft
        sub     x4, x4, 1       // too big: a smaller right element
        b       pairLoop
pairLeft:
        add     x3, x3, 1       // too small: a bigger left element
        b       pairLoop
pairYes:
        mov     w0, 1
        ret
pairNo:
        mov     w0, 0
        ret
''',
    oracle=_pair_sum,
    edges=[
        ('found', {'arr': [1, 2, 4, 7], 'n': 4, 'target': 9}),
        ('not-found', {'arr': [1, 2, 4, 7], 'n': 4, 'target': 10}),
        ('empty', {'arr': [], 'n': 0, 'target': 0}),
        ('one-element-twice', {'arr': [5], 'n': 1, 'target': 10}),
        ('equal-pair', {'arr': [3, 3], 'n': 2, 'target': 6}),
        ('middle-twice', {'arr': [1, 4, 9], 'n': 3, 'target': 8}),
        ('negatives', {'arr': [-8, -3, 0, 6], 'n': 4, 'target': -11}),
        ('extremes', {'arr': [-E61, 0, E61], 'n': 3, 'target': 0}),
        ('largest-target', {'arr': [E61, E61], 'n': 2, 'target': 2 * E61}),
        ('first-and-last', {'arr': [1, 5, 6, 10], 'n': 4, 'target': 11}),
    ],
    gen=_pair_input,
    mutants=[lambda arr, n, target: _pair_sum(arr, n, target, same=True),
             lambda arr, n, target: int(n >= 2 and arr[0] + arr[n - 1] == target),
             lambda arr, n, target: int(any(arr[i] + arr[i + 1] == target for i in range(n - 1)))],
)


def _poly(coeffs, n, x):
    return s64(sum(c * x ** i for i, c in enumerate(coeffs[:n])))


def _poly_input(r):
    n = _length(r, 64)
    x = r.choice([num(r, -10, 10), num(r, LMIN, LMAX), 0, 1, -1])
    return {'coeffs': _with_tail(r, _values(r, n, LMIN, LMAX), -9, 9), 'n': n, 'x': x}


problem(
    slug='evaluate-polynomial', title='Evaluate a Polynomial', difficulty='medium',
    tags=['arrays', 'loops', 'arithmetic'],
    signature='long evaluatePolynomial(const long *coeffs, long n, long x)',
    intro="Write the function `evaluatePolynomial`, which returns coeffs[0] + coeffs[1]·x + coeffs[2]·x² + … + coeffs[n−1]·xⁿ⁻¹. Horner's rule needs one multiplication per coefficient: start from the highest coefficient, and repeatedly multiply by `x` and add the next lower one.",
    details='`n` is between 0 and 64; with no coefficients the value is 0. `coeffs` points to at least `n` elements; use only the first `n`. The arithmetic wraps around as `mul` and `add` do: keep only the low 64 bits of every result.',
    hint='Return the polynomial with coefficients coeffs[0..n-1] at x.',
    reference='''
evaluatePolynomial:
        mov     x3, 0           // value
hornerLoop:
        cbz     x1, hornerDone
        sub     x1, x1, 1       // from the highest coefficient down
        ldr     x4, [x0, x1, lsl 3]
        madd    x3, x3, x2, x4  // value = value * x + coeffs[i]
        b       hornerLoop
hornerDone:
        mov     x0, x3
        ret
''',
    oracle=_poly,
    edges=[
        ('quadratic', {'coeffs': [1, 2, 3], 'n': 3, 'x': 2}),
        ('constant', {'coeffs': [5], 'n': 1, 'x': 100}),
        ('empty', {'coeffs': [], 'n': 0, 'x': 7}),
        ('linear-negative-x', {'coeffs': [0, 1], 'n': 2, 'x': -3}),
        ('gap', {'coeffs': [2, 0, 1], 'n': 3, 'x': -2}),
        ('at-zero', {'coeffs': [9, 8, 7], 'n': 3, 'x': 0}),
        ('at-one', {'coeffs': [9, 8, 7], 'n': 3, 'x': 1}),
        ('at-minus-one', {'coeffs': [9, 8, 7, 6], 'n': 4, 'x': -1}),
        ('wraps', {'coeffs': [0, 0, 1], 'n': 3, 'x': 1 << 32}),
        ('high-power', {'coeffs': [0] * 63 + [1], 'n': 64, 'x': 2}),
        ('not-past-n', {'coeffs': [1, 1, 5], 'n': 2, 'x': 10}),
    ],
    gen=_poly_input,
    mutants=[lambda coeffs, n, x: _poly(coeffs[:n][::-1], n, x), lambda coeffs, n, x: _poly([0] + coeffs[:n], n + 1, x),
             lambda coeffs, n, x: _poly(coeffs, n, x) if n < 2 else _poly(coeffs[1:n], n - 1, x)],
)
