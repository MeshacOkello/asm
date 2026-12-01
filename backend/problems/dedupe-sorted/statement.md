The first `n` elements of `arr` are in nondecreasing order. Write the function `dedupeSorted`, which keeps one copy of each value, moved to the front in order, and returns `m`, the number of distinct values. Afterwards `arr[0]` through `arr[m − 1]` hold the distinct values in increasing order. Leave `arr[m]` through `arr[n − 1]` exactly as they were.

```c
long dedupeSorted(long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 0 and 200. `arr` points to at least `n` elements. Only the first `n` are yours: leave any elements after them unchanged. Return the result in `x0`.

## Examples

```
dedupeSorted([1, 1, 2, 3, 3, 3], 6)  returns 3, arr becomes [1, 2, 3, 3, 3, 3]
dedupeSorted([1, 2, 3], 3)           returns 3
dedupeSorted([5, 5, 5, 5], 4)        returns 1
dedupeSorted([], 0)                  returns 0
dedupeSorted([-4], 1)                returns 1
```
