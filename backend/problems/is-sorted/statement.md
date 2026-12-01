Write the function `isSorted`, which returns 1 if the first `n` elements of `arr` are in nondecreasing order (each one is at least the one before it; equal neighbours are fine) and 0 otherwise.

```c
int isSorted(const long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 0 and 200. Fewer than two elements are always sorted. `arr` points to at least `n` elements; use only the first `n`. Compare the elements as signed numbers. Return the result in `w0`.

## Examples

```
isSorted([1, 2, 2, 3], 4)  returns 1
isSorted([3, 1], 2)        returns 0
isSorted([], 0)            returns 1
isSorted([5], 1)           returns 1
isSorted([1, 2, 3, 0], 3)  returns 1
```
