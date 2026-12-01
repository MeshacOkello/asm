Write the function `mergeSorted`. The first `na` elements of `a` and the first `nb` elements of `b` are each in nondecreasing order. Write all `na + nb` of them to `out` in nondecreasing order, in one pass: repeatedly copy the smaller of the next element of `a` and the next element of `b`, and when one array runs out, copy the rest of the other.

```c
void mergeSorted(const long *a, long na, const long *b, long nb, long *out);
```

The arguments arrive as the calling convention places them: `a` in `x0`, `na` in `x1`, `b` in `x2`, `nb` in `x3` and `out` in `x4`. `na` and `nb` are between 0 and 100. `out` has room for exactly `na + nb` elements and starts out holding garbage. Do not change `a` or `b`; each points to at least as many elements as its count, and only those are part of the input. The function returns nothing.

## Examples

```
mergeSorted([1, 4, 6], 3, [2, 3, 7], 3, [0, 0, 0, 0, 0, 0])  out becomes [1, 2, 3, 4, 6, 7]
mergeSorted([], 0, [5, 6], 2, [-1, -1])                      out becomes [5, 6]
mergeSorted([5, 6], 2, [], 0, [-1, -1])                      out becomes [5, 6]
mergeSorted([1, 1, 2], 3, [1, 2, 2], 3, [9, 9, 9, 9, 9, 9])  out becomes [1, 1, 1, 2, 2, 2]
mergeSorted([1, 2], 2, [3, 4, 5], 3, [0, 0, 0, 0, 0])        out becomes [1, 2, 3, 4, 5]
```
