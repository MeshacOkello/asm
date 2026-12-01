Write the function `alternatingSum`, which returns arr[0] − arr[1] + arr[2] − arr[3] + … over the first `n` elements, **recursively**: the alternating sum of no elements is 0, and otherwise it is arr[0] minus the alternating sum of the n − 1 elements that start at arr[1].

```c
long alternatingSum(const long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 0 and 60. `arr` points to at least `n` elements; use only the first `n`. Each element is between -2⁵⁴ and 2⁵⁴. The recursion nests `n` calls deep, and the stack has room for about 4 KB, so keep each frame small: 32 or 48 bytes is plenty. Return the result in `x0`.

## Examples

```
alternatingSum([10, 3, 5, 1], 4)  returns 11
alternatingSum([], 0)             returns 0
alternatingSum([7], 1)            returns 7
alternatingSum([1, 2, 3], 3)      returns 2
alternatingSum([-4, -6], 2)       returns 2
```
