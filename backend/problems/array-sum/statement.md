Write the function `arraySum`, which returns the sum of the first `n` elements of an array of `long`s.

```c
long arraySum(const long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 0 and 250; the sum of no elements is 0. `arr` points to at least `n` elements; use only the first `n`. Each element is between -2⁵⁴ and 2⁵⁴, so the sum fits in a `long`. Return the result in `x0`.

## Examples

```
arraySum([1, 2, 3, 4], 4)      returns 10
arraySum([], 0)                returns 0
arraySum([-5, 5, -7], 3)       returns -7
arraySum([42], 1)              returns 42
arraySum([10, 20, 30, 99], 3)  returns 60
```
