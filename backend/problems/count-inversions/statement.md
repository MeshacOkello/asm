Write the function `countInversions`, which counts the pairs of positions `i < j` among the first `n` elements of `arr` with `arr[i] > arr[j]`: the pairs that are out of order. A sorted array has none; equal elements are not out of order.

```c
long countInversions(const long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 0 and 32. `arr` points to at least `n` elements; use only the first `n`. Compare elements as signed numbers. Checking every pair with two nested loops is fast enough. Return the result in `x0`.

## Examples

```
countInversions([2, 4, 1, 3, 5], 5)  returns 3
countInversions([1, 2, 3], 3)        returns 0
countInversions([3, 2, 1], 3)        returns 3
countInversions([], 0)               returns 0
countInversions([2, 2, 1], 3)        returns 2
```
