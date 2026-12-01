Write the function `maxSubarraySum`, which returns the largest sum of a run of one or more consecutive elements among the first `n` elements of `arr`. For [-2, 1, -3, 4, -1, 2, 1, -5, 4] the best run is 4, -1, 2, 1, with sum 6. The run cannot be empty, so when every element is negative the answer is the largest element. One pass is enough: the best run that ends at element `i` either extends the best run ending at `i - 1` or starts afresh at `i` (Kadane's algorithm).

```c
long maxSubarraySum(const long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 1 and 150. `arr` points to at least `n` elements; use only the first `n`. Each element is between -2⁵⁰ and 2⁵⁰. Return the result in `x0`.

## Examples

```
maxSubarraySum([-2, 1, -3, 4, -1, 2, 1, -5, 4], 9)  returns 6
maxSubarraySum([-3, -1, -2], 3)                     returns -1
maxSubarraySum([5], 1)                              returns 5
maxSubarraySum([1, 2, 3], 3)                        returns 6
maxSubarraySum([2, -1, 2], 3)                       returns 3
```
