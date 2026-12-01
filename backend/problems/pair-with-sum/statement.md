Write the function `hasPairSum`, which returns 1 if two elements at **different** positions among the first `n` elements of `arr` add up to `target`, and 0 otherwise. The elements are in nondecreasing order, which allows one pass from both ends: if the two current elements add up to less than `target`, move the left one right; if more, move the right one left.

```c
int hasPairSum(const long *arr, long n, long target);
```

The arguments arrive as the calling convention places them: `arr` in `x0`, `n` in `x1` and `target` in `x2`. `n` is between 0 and 200. Each element is between -2⁶¹ and 2⁶¹, and `target` between -2⁶² and 2⁶². Return the result in `w0`.

## Examples

```
hasPairSum([1, 2, 4, 7], 4, 9)   returns 1
hasPairSum([1, 2, 4, 7], 4, 10)  returns 0
hasPairSum([], 0, 0)             returns 0
hasPairSum([5], 1, 10)           returns 0
hasPairSum([3, 3], 2, 6)         returns 1
```
