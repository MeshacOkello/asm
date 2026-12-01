Write the function `binarySearch`, which returns the index of `value` among the first `n` elements of `arr`, or -1 if it is not there. Those elements are in strictly increasing order, so use binary search: compare `value` with the middle element and continue in the half that can contain it. The instruction limit is too small to look at every element of the longest arrays.

```c
long binarySearch(const long *arr, long n, long value);
```

The arguments arrive as the calling convention places them: `arr` in `x0`, `n` in `x1` and `value` in `x2`. `n` is between 0 and 256. `arr` points to at least `n` elements; use only the first `n`. Return the result in `x0`.

## Examples

```
binarySearch([1, 3, 5, 7, 9], 5, 7)    returns 3
binarySearch([1, 3, 5, 7, 9], 5, 4)    returns -1
binarySearch([], 0, 1)                 returns -1
binarySearch([2], 1, 2)                returns 0
binarySearch([-10, -5, 0, 5], 4, -10)  returns 0
```
