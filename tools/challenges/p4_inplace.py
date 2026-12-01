"""In-place updates: functions whose result is the final contents of an array.

The grader checks every element of each named array, including elements past
`n` that belong to the caller, so a write one element too far is caught.
"""
from framework import LMAX, LMIN, array, num, problem, s32, s64, u64

TAIL_NOTE = ('`arr` points to at least `n` elements. Only the first `n` are yours: '
             'leave any elements after them unchanged.')


def _with_tail(r, values, lo=-99, hi=99):
    if r.random() < 0.25:
        return values + array(r, r.randint(1, 3), lo, hi)
    return values


def _length(r, most):
    return r.choice([r.randint(0, 8), r.randint(0, most), most])


def _values(r, n, lo, hi):
    if r.random() < 0.4:
        pool = array(r, r.randint(1, 4), lo, hi)
        return [r.choice(pool) for _ in range(n)]
    if r.random() < 0.5:
        return array(r, n, max(lo, -20), min(hi, 20))
    return array(r, n, lo, hi)


def _arr_input(most, lo=LMIN, hi=LMAX, sort=False):
    def gen(r):
        n = _length(r, most)
        values = _values(r, n, lo, hi)
        return {'arr': _with_tail(r, sorted(values) if sort else values), 'n': n}
    return gen


def _reverse(arr, n):
    arr[:n] = arr[:n][::-1]


def _reverse_whole(arr, n):
    arr[:] = arr[::-1]


def _swap_ends(arr, n):
    if n >= 2:
        arr[0], arr[n - 1] = arr[n - 1], arr[0]


problem(
    slug='reverse-array', title='Reverse an Array', difficulty='easy',
    tags=['arrays', 'in-place'],
    signature='void reverseArray(long *arr, long n)',
    intro='Write the function `reverseArray`, which reverses the order of the first `n` elements of `arr` in place: the first element swaps with the last, the second with the second-to-last, and so on.',
    details=f'`n` is between 0 and 250. {TAIL_NOTE}',
    hint='Reverse arr[0..n-1] in place.',
    reference='''
reverseArray:
        cmp     x1, 1
        b.le    reverseDone             // 0 or 1 elements: nothing to do
        add     x2, x0, x1, lsl 3
        sub     x2, x2, 8               // x2 = &arr[n - 1]
reverseLoop:
        cmp     x0, x2
        b.hs    reverseDone             // the two pointers met
        ldr     x3, [x0]
        ldr     x4, [x2]
        str     x4, [x0], 8             // swap, and move both pointers inward
        str     x3, [x2], -8
        b       reverseLoop
reverseDone:
        ret
''',
    oracle=_reverse,
    memory=('arr',),
    edges=[
        ('odd', {'arr': [1, 2, 3], 'n': 3}),
        ('even', {'arr': [1, 2, 3, 4], 'n': 4}),
        ('empty', {'arr': [], 'n': 0}),
        ('single', {'arr': [7], 'n': 1}),
        ('only-first-n', {'arr': [1, 2, 3, 99], 'n': 3}),
        ('two', {'arr': [LMIN, LMAX], 'n': 2}),
        ('n-zero-with-elements', {'arr': [4, 5], 'n': 0}),
        ('long', {'arr': list(range(250)), 'n': 250}),
    ],
    gen=_arr_input(250),
    mutants=[_reverse_whole, _swap_ends, lambda arr, n: _reverse(arr, n - 1)],
)


def _scale(arr, n, factor, width=s64):
    for i in range(n):
        arr[i] = width(arr[i] * factor)


def _scale_input(r):
    n = _length(r, 250)
    return {'arr': _with_tail(r, _values(r, n, LMIN, LMAX)), 'n': n,
            'factor': r.choice([num(r, -9, 9), num(r, LMIN, LMAX)])}


problem(
    slug='scale-array', title='Scale an Array', difficulty='easy',
    tags=['arrays', 'in-place'],
    signature='void scaleArray(long *arr, long n, long factor)',
    intro='Write the function `scaleArray`, which multiplies each of the first `n` elements of `arr` by `factor`, in place.',
    details=f'`n` is between 0 and 250. {TAIL_NOTE} The products wrap around as `mul` does: keep only the low 64 bits.',
    hint='Multiply arr[0..n-1] by factor in place.',
    reference='''
scaleArray:
        cbz     x1, scaleDone
        ldr     x3, [x0]
        mul     x3, x3, x2
        str     x3, [x0], 8     // *arr++ *= factor
        sub     x1, x1, 1
        b       scaleArray
scaleDone:
        ret
''',
    oracle=_scale,
    memory=('arr',),
    edges=[
        ('double', {'arr': [1, 2, 3], 'n': 3, 'factor': 2}),
        ('negate', {'arr': [5, -6], 'n': 2, 'factor': -1}),
        ('empty', {'arr': [], 'n': 0, 'factor': 9}),
        ('zero-factor', {'arr': [4, 5, 6], 'n': 3, 'factor': 0}),
        ('only-first-n', {'arr': [1, 1, 1], 'n': 2, 'factor': 10}),
        ('past-32-bits', {'arr': [1 << 20, -(1 << 20)], 'n': 2, 'factor': 1 << 20}),
        ('wraps', {'arr': [LMAX, LMIN], 'n': 2, 'factor': 2}),
    ],
    gen=_scale_input,
    mutants=[lambda arr, n, factor: _scale(arr, n - 1, factor), lambda arr, n, factor: _scale(arr, n, factor, s32),
             lambda arr, n, factor: _scale(arr, min(n + 1, len(arr)), factor)],
)

E54 = 1 << 54


def _prefix(arr, n, inclusive=True):
    total = 0
    for i in range(n):
        if inclusive:
            total += arr[i]
            arr[i] = total
        else:
            arr[i], total = total, total + arr[i]


def _pairwise(arr, n):
    original = arr[:n]
    for i in range(1, n):
        arr[i] = original[i] + original[i - 1]


problem(
    slug='prefix-sums', title='Prefix Sums', difficulty='easy', tags=['arrays', 'in-place'],
    signature='void prefixSums(long *arr, long n)',
    intro='Write the function `prefixSums`, which replaces each of the first `n` elements of `arr` with the sum of itself and every element before it: afterwards `arr[i]` holds the old arr[0] + … + arr[i].',
    details=f'`n` is between 0 and 250. {TAIL_NOTE} Each element is between -2⁵⁴ and 2⁵⁴, so every sum fits in a `long`.',
    hint='Replace arr[i] with arr[0] + ... + arr[i].',
    reference='''
prefixSums:
        mov     x2, 0           // running total
prefixLoop:
        cbz     x1, prefixDone
        ldr     x3, [x0]
        add     x2, x2, x3
        str     x2, [x0], 8
        sub     x1, x1, 1
        b       prefixLoop
prefixDone:
        ret
''',
    oracle=_prefix,
    memory=('arr',),
    edges=[
        ('four', {'arr': [1, 2, 3, 4], 'n': 4}),
        ('empty', {'arr': [], 'n': 0}),
        ('single', {'arr': [5], 'n': 1}),
        ('signs', {'arr': [3, -3, 3, -3], 'n': 4}),
        ('only-first-n', {'arr': [1, 1, 1, 1], 'n': 3}),
        ('largest', {'arr': [E54] * 250, 'n': 250}),
        ('smallest', {'arr': [-E54] * 250, 'n': 250}),
    ],
    gen=_arr_input(250, -E54, E54),
    mutants=[lambda arr, n: _prefix(arr, n, inclusive=False), _pairwise,
             lambda arr, n: _prefix(arr, min(n + 1, len(arr)))],
)


def _rotate(arr, n, k):
    if n:
        k %= n
        arr[:n] = arr[n - k:n] + arr[:n - k]


def _rotate_input(r):
    n = _length(r, 100)
    k = r.choice([r.randint(0, max(n, 1) * 2), num(r, 0, 10**9), n])
    return {'arr': _with_tail(r, _values(r, n, LMIN, LMAX)), 'n': n, 'k': k}


problem(
    slug='rotate-right', title='Rotate an Array', difficulty='medium',
    tags=['arrays', 'in-place', 'helper-functions'],
    signature='void rotateRight(long *arr, long n, long k)',
    intro='Write the function `rotateRight`, which rotates the first `n` elements of `arr` right by `k` places in place: each element moves `k` positions toward the end, and elements pushed off the end come back in at the front. Rotating [1, 2, 3, 4, 5] right by 2 gives [4, 5, 1, 2, 3]. Rotating by `n` changes nothing, so only `k` modulo `n` matters. One neat way: reverse the whole range, then reverse its first `k` elements, then the rest. A helper that reverses a range makes that three calls.',
    details=f'`n` is between 0 and 100, and `k` between 0 and 10⁹. {TAIL_NOTE} Moving everything one place at a time, `k` times, is too slow.',
    hint='Rotate arr[0..n-1] right by k places.',
    reference='''
// reverseRange(first, last): reverse the elements from *first to *last.
reverseRange:
        cmp     x0, x1
        b.hs    reverseRangeDone
        ldr     x2, [x0]
        ldr     x3, [x1]
        str     x3, [x0], 8
        str     x2, [x1], -8
        b       reverseRange
reverseRangeDone:
        ret

        .equ    ROTATE_STACK_BYTECOUNT, 48
rotateRight:
        cbz     x1, rotateReturn        // no elements
        udiv    x3, x2, x1
        msub    x2, x3, x1, x2          // k %= n
        cbz     x2, rotateReturn        // a whole number of turns
        stp     x29, x30, [sp, -ROTATE_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        str     x21, [sp, 32]
        mov     x19, x0                 // arr
        mov     x20, x1                 // n
        mov     x21, x2                 // k
        add     x1, x19, x20, lsl 3
        sub     x1, x1, 8
        bl      reverseRange            // reverse arr[0 .. n-1]
        mov     x0, x19
        add     x1, x19, x21, lsl 3
        sub     x1, x1, 8
        bl      reverseRange            // reverse arr[0 .. k-1]
        add     x0, x19, x21, lsl 3
        add     x1, x19, x20, lsl 3
        sub     x1, x1, 8
        bl      reverseRange            // reverse arr[k .. n-1]
        ldr     x21, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], ROTATE_STACK_BYTECOUNT
rotateReturn:
        ret
''',
    oracle=_rotate,
    memory=('arr',),
    edges=[
        ('by-two', {'arr': [1, 2, 3, 4, 5], 'n': 5, 'k': 2}),
        ('by-zero', {'arr': [1, 2, 3], 'n': 3, 'k': 0}),
        ('by-n', {'arr': [1, 2, 3], 'n': 3, 'k': 3}),
        ('more-than-n', {'arr': [1, 2, 3, 4], 'n': 4, 'k': 5}),
        ('empty', {'arr': [], 'n': 0, 'k': 7}),
        ('single', {'arr': [9], 'n': 1, 'k': 10**9}),
        ('only-first-n', {'arr': [1, 2, 3, 99], 'n': 3, 'k': 1}),
        ('by-n-minus-one', {'arr': [1, 2, 3, 4, 5, 6], 'n': 6, 'k': 5}),
        ('huge-k', {'arr': list(range(100)), 'n': 100, 'k': 10**9 + 7}),
    ],
    gen=_rotate_input,
    mutants=[lambda arr, n, k: _rotate(arr, n, -k), lambda arr, n, k: _rotate(arr, n, min(k, n - 1) if n else 0),
             lambda arr, n, k: _rotate(arr, len(arr), k)],
)


def _remove(arr, n, value, tail=None):
    kept = [v for v in arr[:n] if v != value]
    arr[:len(kept)] = kept
    if tail is not None:
        arr[len(kept):n] = [tail] * (n - len(kept))
    return len(kept)


def _remove_swap(arr, n, value):
    i = 0
    while i < n:
        if arr[i] == value:
            arr[i] = arr[n - 1]
            n -= 1
        else:
            i += 1
    return n


def _remove_input(r):
    n = _length(r, 200)
    values = _values(r, n, LMIN, LMAX)
    value = r.choice(values) if values and r.random() < 0.85 else num(r, LMIN, LMAX)
    return {'arr': _with_tail(r, values), 'n': n, 'value': value}


problem(
    slug='remove-value', title='Remove a Value', difficulty='medium',
    tags=['arrays', 'in-place'],
    signature='long removeValue(long *arr, long n, long value)',
    intro='Write the function `removeValue`, which removes every element equal to `value` from the first `n` elements of `arr`, moving the elements that remain to the front without changing their order, and returns `m`, how many remain. Afterwards `arr[0]` through `arr[m − 1]` are the kept elements. Leave `arr[m]` through `arr[n − 1]` exactly as they were: walking the array with a read index and a write index never touches them.',
    details=f'`n` is between 0 and 200. {TAIL_NOTE}',
    hint='Compact arr[0..n-1] without value; return the new count.',
    reference='''
removeValue:
        mov     x3, 0           // write index
        mov     x4, 0           // read index
removeLoop:
        cmp     x4, x1
        b.ge    removeDone
        ldr     x5, [x0, x4, lsl 3]
        cmp     x5, x2
        b.eq    removeSkip      // drop this one
        str     x5, [x0, x3, lsl 3]
        add     x3, x3, 1
removeSkip:
        add     x4, x4, 1
        b       removeLoop
removeDone:
        mov     x0, x3
        ret
''',
    oracle=_remove,
    memory=('arr',),
    edges=[
        ('three-twos', {'arr': [2, 1, 2, 3, 2], 'n': 5, 'value': 2}),
        ('none', {'arr': [1, 2, 3], 'n': 3, 'value': 9}),
        ('all', {'arr': [4, 4, 4], 'n': 3, 'value': 4}),
        ('empty', {'arr': [], 'n': 0, 'value': 1}),
        ('keep-order', {'arr': [5, 0, 6, 0, 7], 'n': 5, 'value': 0}),
        ('first-only', {'arr': [8, 1, 2], 'n': 3, 'value': 8}),
        ('last-only', {'arr': [1, 2, 8], 'n': 3, 'value': 8}),
        ('only-first-n', {'arr': [3, 1, 3, 3], 'n': 3, 'value': 3}),
        ('extremes', {'arr': [LMIN, LMAX, LMIN], 'n': 3, 'value': LMIN}),
    ],
    gen=_remove_input,
    mutants=[lambda arr, n, value: _remove(arr, n, value, tail=0), _remove_swap,
             lambda arr, n, value: n - arr[:n].count(value)],
)


def _dedupe(arr, n, tail=None):
    kept = []
    for v in arr[:n]:
        if not kept or kept[-1] != v:
            kept.append(v)
    arr[:len(kept)] = kept
    if tail is not None:
        arr[len(kept):n] = [tail] * (n - len(kept))
    return len(kept)


problem(
    slug='dedupe-sorted', title='Remove Duplicates from a Sorted Array', difficulty='medium',
    tags=['arrays', 'in-place'],
    signature='long dedupeSorted(long *arr, long n)',
    intro='The first `n` elements of `arr` are in nondecreasing order. Write the function `dedupeSorted`, which keeps one copy of each value, moved to the front in order, and returns `m`, the number of distinct values. Afterwards `arr[0]` through `arr[m − 1]` hold the distinct values in increasing order. Leave `arr[m]` through `arr[n − 1]` exactly as they were.',
    details=f'`n` is between 0 and 200. {TAIL_NOTE}',
    hint='Keep one copy of each value; return the new count.',
    reference='''
dedupeSorted:
        cbz     x1, dedupeEmpty
        mov     x3, 1           // write index: arr[0] is always kept
        mov     x4, 1           // read index
        ldr     x5, [x0]        // the last value kept
dedupeLoop:
        cmp     x4, x1
        b.ge    dedupeDone
        ldr     x6, [x0, x4, lsl 3]
        cmp     x6, x5
        b.eq    dedupeSkip      // a repeat
        str     x6, [x0, x3, lsl 3]
        add     x3, x3, 1
        mov     x5, x6
dedupeSkip:
        add     x4, x4, 1
        b       dedupeLoop
dedupeDone:
        mov     x0, x3
        ret
dedupeEmpty:
        mov     x0, 0
        ret
''',
    oracle=_dedupe,
    memory=('arr',),
    edges=[
        ('repeats', {'arr': [1, 1, 2, 3, 3, 3], 'n': 6}),
        ('none', {'arr': [1, 2, 3], 'n': 3}),
        ('all-equal', {'arr': [5, 5, 5, 5], 'n': 4}),
        ('empty', {'arr': [], 'n': 0}),
        ('single', {'arr': [-4], 'n': 1}),
        ('only-first-n', {'arr': [1, 1, 2, 2], 'n': 3}),
        ('extremes', {'arr': [LMIN, LMIN, 0, LMAX, LMAX], 'n': 5}),
    ],
    gen=_arr_input(200, sort=True),
    mutants=[lambda arr, n: _dedupe(arr, n, tail=0), lambda arr, n: _dedupe(arr, n) + 1 if n else 1,
             lambda arr, n: _dedupe(arr, n - 1) if n else 0],
)


def _sort(arr, n, key=None, reverse=False):
    arr[:n] = sorted(arr[:n], key=key, reverse=reverse)


problem(
    slug='insertion-sort', title='Sort an Array', difficulty='medium',
    tags=['arrays', 'in-place', 'sorting'],
    signature='void sortArray(long *arr, long n)',
    intro='Write the function `sortArray`, which sorts the first `n` elements of `arr` into nondecreasing order, in place. Insertion sort is a good fit: take each element in turn and shift the larger elements before it one place right until its spot opens up.',
    details=f'`n` is between 0 and 32. {TAIL_NOTE} Compare elements as signed numbers.',
    hint='Sort arr[0..n-1] in place, smallest first.',
    reference='''
sortArray:
        mov     x2, 1                   // i
sortOuter:
        cmp     x2, x1
        b.ge    sortDone
        ldr     x3, [x0, x2, lsl 3]     // key = arr[i]
        sub     x4, x2, 1               // j = i - 1
sortInner:
        cmp     x4, 0
        b.lt    sortPlace
        ldr     x5, [x0, x4, lsl 3]
        cmp     x5, x3
        b.le    sortPlace               // arr[j] <= key: key goes after it
        add     x6, x4, 1
        str     x5, [x0, x6, lsl 3]     // arr[j + 1] = arr[j]
        sub     x4, x4, 1
        b       sortInner
sortPlace:
        add     x6, x4, 1
        str     x3, [x0, x6, lsl 3]     // arr[j + 1] = key
        add     x2, x2, 1
        b       sortOuter
sortDone:
        ret
''',
    oracle=_sort,
    memory=('arr',),
    edges=[
        ('small', {'arr': [3, 1, 2], 'n': 3}),
        ('repeats', {'arr': [5, 1, 5, 1, 3], 'n': 5}),
        ('empty', {'arr': [], 'n': 0}),
        ('single', {'arr': [7], 'n': 1}),
        ('negatives', {'arr': [-1, -10, 0, 10], 'n': 4}),
        ('only-first-n', {'arr': [3, 2, 1, 0], 'n': 3}),
        ('extremes', {'arr': [LMAX, -1, LMIN, 0, 1], 'n': 5}),
        ('reversed-32', {'arr': list(range(32, 0, -1)), 'n': 32}),
        ('sorted-32', {'arr': list(range(32)), 'n': 32}),
    ],
    gen=_arr_input(32),
    mutants=[lambda arr, n: _sort(arr, n, key=u64), lambda arr, n: _sort(arr, n, reverse=True),
             lambda arr, n: _sort(arr, min(n + 1, len(arr)))],
)


def _move_zeros(arr, n):
    kept = [v for v in arr[:n] if v != 0]
    arr[:n] = kept + [0] * (n - len(kept))


def _move_zeros_swap(arr, n):
    last = n - 1
    i = 0
    while i < last:
        if arr[i] == 0:
            arr[i], arr[last] = arr[last], arr[i]
            last -= 1
        else:
            i += 1


def _zeros_input(r):
    n = _length(r, 200)
    values = [0 if r.random() < 0.35 else num(r, LMIN, LMAX) for _ in range(n)]
    return {'arr': _with_tail(r, values), 'n': n}


problem(
    slug='move-zeros', title='Move Zeros to the End', difficulty='medium',
    tags=['arrays', 'in-place'],
    signature='void moveZerosToEnd(long *arr, long n)',
    intro='Write the function `moveZerosToEnd`, which moves every 0 among the first `n` elements of `arr` to the end of that range, in place. The other elements must keep their original order: [0, 3, 0, 1, 2] becomes [3, 1, 2, 0, 0].',
    details=f'`n` is between 0 and 200. {TAIL_NOTE}',
    hint='Move the zeros in arr[0..n-1] to its end, keeping the order of the rest.',
    reference='''
moveZerosToEnd:
        mov     x2, 0           // write index
        mov     x3, 0           // read index
zerosCompact:
        cmp     x3, x1
        b.ge    zerosFill
        ldr     x4, [x0, x3, lsl 3]
        cbz     x4, zerosSkip
        str     x4, [x0, x2, lsl 3]     // keep the nonzero elements, in order
        add     x2, x2, 1
zerosSkip:
        add     x3, x3, 1
        b       zerosCompact
zerosFill:
        cmp     x2, x1
        b.ge    zerosDone
        str     xzr, [x0, x2, lsl 3]    // then zeros up to n
        add     x2, x2, 1
        b       zerosFill
zerosDone:
        ret
''',
    oracle=_move_zeros,
    memory=('arr',),
    edges=[
        ('mixed', {'arr': [0, 3, 0, 1, 2], 'n': 5}),
        ('no-zeros', {'arr': [1, 2, 3], 'n': 3}),
        ('all-zeros', {'arr': [0, 0, 0], 'n': 3}),
        ('empty', {'arr': [], 'n': 0}),
        ('zero-last', {'arr': [4, 5, 0], 'n': 3}),
        ('only-first-n', {'arr': [0, 1, 0, 7], 'n': 3}),
        ('order-matters', {'arr': [0, 9, 8, 7, 0, 6], 'n': 6}),
        ('extremes', {'arr': [LMIN, 0, LMAX], 'n': 3}),
    ],
    gen=_zeros_input,
    mutants=[_move_zeros_swap, lambda arr, n: arr.__setitem__(slice(0, n), [0] * arr[:n].count(0) + [v for v in arr[:n] if v]),
             lambda arr, n: _move_zeros(arr, n - 1) if n else None],
)


def _merge(a, na, b, nb, out):
    out[:] = sorted(a[:na] + b[:nb])


def _merge_input(r):
    na, nb = _length(r, 100), _length(r, 100)
    pool = array(r, 4, LMIN, LMAX)
    pick = lambda n: sorted(r.choice(pool) if r.random() < 0.3 else num(r, LMIN, LMAX) for _ in range(n))
    a, b = pick(na), pick(nb)
    out = [r.choice([-1, 0x5A5A5A5A5A5A5A5A, num(r, LMIN, LMAX)]) for _ in range(na + nb)]
    return {'a': _with_tail(r, a), 'na': na, 'b': _with_tail(r, b), 'nb': nb, 'out': out}


def _merge_stop_early(a, na, b, nb, out):
    i = j = k = 0
    while i < na and j < nb:
        if a[i] <= b[j]:
            out[k] = a[i]
            i += 1
        else:
            out[k] = b[j]
            j += 1
        k += 1


problem(
    slug='merge-sorted', title='Merge Two Sorted Arrays', difficulty='medium',
    tags=['arrays', 'loops'],
    signature='void mergeSorted(const long *a, long na, const long *b, long nb, long *out)',
    intro='Write the function `mergeSorted`. The first `na` elements of `a` and the first `nb` elements of `b` are each in nondecreasing order. Write all `na + nb` of them to `out` in nondecreasing order, in one pass: repeatedly copy the smaller of the next element of `a` and the next element of `b`, and when one array runs out, copy the rest of the other.',
    details='`na` and `nb` are between 0 and 100. `out` has room for exactly `na + nb` elements and starts out holding garbage. Do not change `a` or `b`; each points to at least as many elements as its count, and only those are part of the input.',
    hint='Merge a[0..na-1] and b[0..nb-1] into out.',
    reference='''
mergeSorted:
mergeLoop:
        cbz     x1, mergeRestB          // a is used up
        cbz     x3, mergeRestA          // b is used up
        ldr     x5, [x0]
        ldr     x6, [x2]
        cmp     x5, x6
        b.gt    mergeTakeB
        str     x5, [x4], 8             // a's element is smaller or equal
        add     x0, x0, 8
        sub     x1, x1, 1
        b       mergeLoop
mergeTakeB:
        str     x6, [x4], 8
        add     x2, x2, 8
        sub     x3, x3, 1
        b       mergeLoop
mergeRestA:
        cbz     x1, mergeDone
        ldr     x5, [x0], 8
        str     x5, [x4], 8
        sub     x1, x1, 1
        b       mergeRestA
mergeRestB:
        cbz     x3, mergeDone
        ldr     x6, [x2], 8
        str     x6, [x4], 8
        sub     x3, x3, 1
        b       mergeRestB
mergeDone:
        ret
''',
    oracle=_merge,
    memory=('out', 'a', 'b'),
    edges=[
        ('interleaved', {'a': [1, 4, 6], 'na': 3, 'b': [2, 3, 7], 'nb': 3, 'out': [0] * 6}),
        ('a-empty', {'a': [], 'na': 0, 'b': [5, 6], 'nb': 2, 'out': [-1, -1]}),
        ('b-empty', {'a': [5, 6], 'na': 2, 'b': [], 'nb': 0, 'out': [-1, -1]}),
        ('repeats', {'a': [1, 1, 2], 'na': 3, 'b': [1, 2, 2], 'nb': 3, 'out': [9] * 6}),
        ('a-first', {'a': [1, 2], 'na': 2, 'b': [3, 4, 5], 'nb': 3, 'out': [0] * 5}),
        ('b-first', {'a': [10, 20], 'na': 2, 'b': [-5, -1], 'nb': 2, 'out': [7] * 4}),
        ('both-empty', {'a': [], 'na': 0, 'b': [], 'nb': 0, 'out': []}),
        ('extra-input', {'a': [1, 3, 0], 'na': 2, 'b': [2, -9], 'nb': 1, 'out': [0] * 3}),
        ('extremes', {'a': [LMIN, LMAX], 'na': 2, 'b': [-1, 0], 'nb': 2, 'out': [5] * 4}),
    ],
    gen=_merge_input,
    mutants=[lambda a, na, b, nb, out: out.__setitem__(slice(None), a[:na] + b[:nb]), _merge_stop_early,
             lambda a, na, b, nb, out: out.__setitem__(slice(None), sorted(a[:na] + b[:nb], key=u64))],
)


def _partition(arr, n):
    values = arr[:n]
    arr[:n] = [v for v in values if v < 0] + [v for v in values if v == 0] + [v for v in values if v > 0]


def _dutch(arr, n):
    a = arr[:n]
    lo = mid = 0
    hi = n - 1
    while mid <= hi:
        if a[mid] < 0:
            a[lo], a[mid] = a[mid], a[lo]
            lo += 1
            mid += 1
        elif a[mid] == 0:
            mid += 1
        else:
            a[mid], a[hi] = a[hi], a[mid]
            hi -= 1
    arr[:n] = a


def _partition_input(r):
    n = _length(r, 64)
    values = [r.choice([0, num(r, LMIN, -1), num(r, 1, LMAX), num(r, -9, 9)]) for _ in range(n)]
    return {'arr': _with_tail(r, values), 'n': n}


problem(
    slug='partition-by-sign', title='Stable Partition by Sign', difficulty='hard',
    tags=['arrays', 'in-place', 'stack-frames'],
    signature='void partitionBySign(long *arr, long n)',
    intro='Write the function `partitionBySign`, which rearranges the first `n` elements of `arr` so that the negative numbers come first, then the zeros, then the positive numbers. Each group keeps the order its elements had: [3, -1, 0, -2, 5] becomes [-1, -2, 0, 3, 5]. Keeping that order in place is awkward; it is simpler to copy the elements, group by group, into a scratch array on the stack, then copy them back.',
    details=f'`n` is between 0 and 64, so a scratch array needs at most 512 bytes. {TAIL_NOTE} Restore `sp` before you return.',
    hint='Negatives, then zeros, then positives, each group in its original order.',
    reference='''
        .equ    PARTITION_BUFFER, 512   // room for 64 longs
partitionBySign:
        sub     sp, sp, PARTITION_BUFFER
        mov     x2, 0                   // elements copied to the buffer
        mov     x3, 0
partitionNegatives:
        cmp     x3, x1
        b.ge    partitionZerosStart
        ldr     x4, [x0, x3, lsl 3]
        cmp     x4, 0
        b.ge    partitionNegativesNext
        str     x4, [sp, x2, lsl 3]
        add     x2, x2, 1
partitionNegativesNext:
        add     x3, x3, 1
        b       partitionNegatives
partitionZerosStart:
        mov     x3, 0
partitionZeros:
        cmp     x3, x1
        b.ge    partitionPositivesStart
        ldr     x4, [x0, x3, lsl 3]
        cbnz    x4, partitionZerosNext
        str     x4, [sp, x2, lsl 3]
        add     x2, x2, 1
partitionZerosNext:
        add     x3, x3, 1
        b       partitionZeros
partitionPositivesStart:
        mov     x3, 0
partitionPositives:
        cmp     x3, x1
        b.ge    partitionCopyStart
        ldr     x4, [x0, x3, lsl 3]
        cmp     x4, 0
        b.le    partitionPositivesNext
        str     x4, [sp, x2, lsl 3]
        add     x2, x2, 1
partitionPositivesNext:
        add     x3, x3, 1
        b       partitionPositives
partitionCopyStart:
        mov     x3, 0
partitionCopy:
        cmp     x3, x1
        b.ge    partitionDone
        ldr     x4, [sp, x3, lsl 3]
        str     x4, [x0, x3, lsl 3]
        add     x3, x3, 1
        b       partitionCopy
partitionDone:
        add     sp, sp, PARTITION_BUFFER
        ret
''',
    oracle=_partition,
    memory=('arr',),
    edges=[
        ('mixed', {'arr': [3, -1, 0, -2, 5], 'n': 5}),
        ('already-grouped', {'arr': [-3, 0, 4], 'n': 3}),
        ('reversed-groups', {'arr': [4, 0, -3], 'n': 3}),
        ('empty', {'arr': [], 'n': 0}),
        ('order-kept', {'arr': [2, 1, -2, -1, 0, 0], 'n': 6}),
        ('only-first-n', {'arr': [1, -1, 0, -5], 'n': 3}),
        ('all-zeros', {'arr': [0, 0, 0], 'n': 3}),
        ('extremes', {'arr': [LMAX, LMIN, 0, -1, 1], 'n': 5}),
    ],
    gen=_partition_input,
    mutants=[_dutch, lambda arr, n: arr.__setitem__(slice(0, n), [v for v in arr[:n] if v < 0] + [v for v in arr[:n] if v >= 0]),
             lambda arr, n: arr.__setitem__(slice(0, n), sorted(arr[:n]))],
)


def _transpose(matrix, n):
    original = matrix[:]
    for i in range(n):
        for j in range(n):
            matrix[i * n + j] = original[j * n + i]


def _swap_everything(matrix, n):
    for i in range(n):
        for j in range(n):
            matrix[i * n + j], matrix[j * n + i] = matrix[j * n + i], matrix[i * n + j]


def _rotate_matrix(matrix, n):
    original = matrix[:]
    for i in range(n):
        for j in range(n):
            matrix[i * n + j] = original[(n - 1 - j) * n + i]


def _matrix_input(r):
    n = r.randint(0, 16)
    return {'matrix': _values(r, n * n, LMIN, LMAX), 'n': n}


problem(
    slug='transpose-matrix', title='Transpose a Matrix', difficulty='medium',
    tags=['arrays', 'in-place', 'loops'],
    signature='void transpose(long *matrix, long n)',
    intro='`matrix` holds an `n`×`n` matrix in row-major order: the element in row `i`, column `j` is `matrix[i*n + j]`. Write the function `transpose`, which transposes it in place, so that afterwards the element in row `i`, column `j` is the one that was in row `j`, column `i`. Swap each element above the diagonal with its mirror image below it, once.',
    details='`n` is between 0 and 16, and `matrix` has exactly n·n elements.',
    hint='Transpose the n x n row-major matrix in place.',
    reference='''
transpose:
        mov     x2, 0                   // i
transposeRow:
        cmp     x2, x1
        b.ge    transposeDone
        add     x3, x2, 1               // j, from just right of the diagonal
transposeColumn:
        cmp     x3, x1
        b.ge    transposeNextRow
        madd    x4, x2, x1, x3          // i*n + j
        madd    x5, x3, x1, x2          // j*n + i
        ldr     x6, [x0, x4, lsl 3]
        ldr     x7, [x0, x5, lsl 3]
        str     x7, [x0, x4, lsl 3]
        str     x6, [x0, x5, lsl 3]
        add     x3, x3, 1
        b       transposeColumn
transposeNextRow:
        add     x2, x2, 1
        b       transposeRow
transposeDone:
        ret
''',
    oracle=_transpose,
    memory=('matrix',),
    edges=[
        ('two-by-two', {'matrix': [1, 2, 3, 4], 'n': 2}),
        ('three-by-three', {'matrix': [1, 2, 3, 4, 5, 6, 7, 8, 9], 'n': 3}),
        ('empty', {'matrix': [], 'n': 0}),
        ('one-by-one', {'matrix': [42], 'n': 1}),
        ('symmetric', {'matrix': [1, 7, 7, 1], 'n': 2}),
        ('largest', {'matrix': list(range(256)), 'n': 16}),
        ('four-by-four', {'matrix': list(range(100, 116)), 'n': 4}),
    ],
    gen=_matrix_input,
    mutants=[_swap_everything, _rotate_matrix, lambda matrix, n: _transpose(matrix, n) if n < 3 else None],
)


def _histogram(data, n, counts, k, zero=True, shift=0):
    if zero:
        counts[:] = [0] * k
    for v in data[:n]:
        if 0 <= v + shift < k:
            counts[v + shift] += 1


def _histogram_input(r):
    k = r.choice([r.randint(1, 8), r.randint(1, 64)])
    n = _length(r, 200)
    data = [r.randrange(k) for _ in range(n)]
    if r.random() < 0.25:
        data += [r.randrange(k) for _ in range(r.randint(1, 3))]
    counts = [r.choice([0, -1, num(r, -999, 999)]) for _ in range(k)]
    return {'data': data, 'n': n, 'counts': counts, 'k': k}


problem(
    slug='histogram', title='Histogram', difficulty='medium', tags=['arrays', 'loops'],
    signature='void histogram(const long *data, long n, long *counts, long k)',
    intro='Write the function `histogram`, which counts how often each value occurs among the first `n` elements of `data`. Every one of those values is between 0 and k − 1; afterwards `counts[v]` must hold the number of times `v` occurs, for every `v` from 0 to k − 1. `counts` starts out holding garbage, so set every entry, including those for values that never occur.',
    details='`n` is between 0 and 200, and `k` between 1 and 64. `counts` has exactly `k` elements. `data` points to at least `n` elements; count only the first `n`, and do not change `data`.',
    hint='Set counts[v] to the number of times v occurs in data[0..n-1].',
    reference='''
histogram:
        mov     x4, 0
histogramClear:
        cmp     x4, x3
        b.ge    histogramCount
        str     xzr, [x2, x4, lsl 3]    // counts[i] = 0
        add     x4, x4, 1
        b       histogramClear
histogramCount:
        cbz     x1, histogramDone
        ldr     x5, [x0], 8             // v = *data++
        ldr     x6, [x2, x5, lsl 3]
        add     x6, x6, 1
        str     x6, [x2, x5, lsl 3]     // counts[v]++
        sub     x1, x1, 1
        b       histogramCount
histogramDone:
        ret
''',
    oracle=_histogram,
    memory=('counts', 'data'),
    edges=[
        ('small', {'data': [0, 1, 1, 2, 1], 'n': 5, 'counts': [0, 0, 0], 'k': 3}),
        ('garbage-counts', {'data': [2, 2], 'n': 2, 'counts': [7, -1, 99, 5], 'k': 4}),
        ('empty', {'data': [], 'n': 0, 'counts': [3, 3], 'k': 2}),
        ('one-bucket', {'data': [0, 0, 0], 'n': 3, 'counts': [-5], 'k': 1}),
        ('only-first-n', {'data': [1, 0, 1, 1], 'n': 2, 'counts': [0, 0], 'k': 2}),
        ('last-bucket', {'data': [63, 63, 0], 'n': 3, 'counts': [1] * 64, 'k': 64}),
    ],
    gen=_histogram_input,
    mutants=[lambda data, n, counts, k: _histogram(data, n, counts, k, zero=False),
             lambda data, n, counts, k: _histogram(data, min(n + 1, len(data)), counts, k),
             lambda data, n, counts, k: _histogram(data, n, counts, k, shift=1)],
)


def _increment(digits, n, start=None, carry=True):
    i = n - 1 if start is None else start
    while i >= 0 and i < len(digits):
        if digits[i] == 9 and carry:
            digits[i] = 0
            i -= 1
        else:
            digits[i] = (digits[i] + 1) % 10
            return 0
    return 1


def _digits_input(r):
    n = r.choice([r.randint(1, 6), r.randint(1, 60)])
    digits = [r.randrange(10) for _ in range(n)]
    if r.random() < 0.5:
        nines = r.randint(1, n)
        digits[n - nines:] = [9] * nines
    if r.random() < 0.2:
        digits += [r.randrange(10) for _ in range(r.randint(1, 2))]
    return {'digits': digits, 'n': n}


problem(
    slug='increment-digits', title='Add One to a Decimal Number', difficulty='medium',
    tags=['arrays', 'in-place', 'loops'],
    signature='long incrementDigits(long *digits, long n)',
    intro='A number is stored as an array of decimal digits, one per element, **most significant digit first**: 1, 2, 9 is 129. Write the function `incrementDigits`, which adds one to the number in place, carrying as needed (129 becomes 1, 3, 0), and returns the carry out of the most significant digit: 1 if every digit was 9 (they all become 0), and 0 otherwise.',
    details='`n` is between 1 and 60, and each of the first `n` elements is between 0 and 9. `digits` points to at least `n` elements; leave any elements after the first `n` unchanged.',
    hint='Add one to the number digits[0..n-1]; return the carry out.',
    reference='''
incrementDigits:
        sub     x1, x1, 1               // i = n - 1, the least significant digit
incrementLoop:
        cmp     x1, 0
        b.lt    incrementCarry          // carried out of the top digit
        ldr     x2, [x0, x1, lsl 3]
        cmp     x2, 9
        b.ne    incrementBump
        str     xzr, [x0, x1, lsl 3]    // 9 + 1: write 0 and carry
        sub     x1, x1, 1
        b       incrementLoop
incrementBump:
        add     x2, x2, 1
        str     x2, [x0, x1, lsl 3]
        mov     x0, 0
        ret
incrementCarry:
        mov     x0, 1
        ret
''',
    oracle=_increment,
    memory=('digits',),
    edges=[
        ('carry-once', {'digits': [1, 2, 9], 'n': 3}),
        ('no-carry', {'digits': [4, 5], 'n': 2}),
        ('all-nines', {'digits': [9, 9, 9], 'n': 3}),
        ('single-nine', {'digits': [9], 'n': 1}),
        ('zero', {'digits': [0], 'n': 1}),
        ('only-first-n', {'digits': [1, 9, 9, 5], 'n': 3}),
        ('inner-zeros', {'digits': [1, 0, 0, 9], 'n': 4}),
        ('long-carry', {'digits': [8] + [9] * 59, 'n': 60}),
    ],
    gen=_digits_input,
    mutants=[lambda digits, n: _increment(digits, n, start=0), lambda digits, n: _increment(digits, n, carry=False),
             lambda digits, n: _increment(digits, n, start=n)],
)
