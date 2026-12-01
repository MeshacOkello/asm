Write the function `kthSmallest`, which returns the value that would be at index `k` if the first `n` elements of `arr` were sorted into nondecreasing order: k = 0 is the smallest. Quickselect finds it without sorting everything: partition the elements around a pivot as quicksort does, then continue, recursively, only in the part that contains index `k`. A recursive call that is the last thing a function does can simply be a branch.

```c
long kthSmallest(long *arr, long n, long k);
```

The arguments arrive as the calling convention places them: `arr` in `x0`, `n` in `x1` and `k` in `x2`. `n` is between 1 and 32, and `k` between 0 and n − 1. Values may repeat. You may rearrange the elements of `arr`; only the returned value is checked. Return the result in `x0`.

## Examples

```
kthSmallest([7, 1, 5, 3, 9], 5, 2)  returns 5
kthSmallest([4, 2, 8], 3, 0)        returns 2
kthSmallest([4, 2, 8], 3, 2)        returns 8
kthSmallest([-6], 1, 0)             returns -6
kthSmallest([3, 1, 3, 1, 3], 5, 3)  returns 3
```
