Write the function `countDistinct`, which returns how many different values occur among the first `n` elements of `arr`. Those elements are in nondecreasing order, so equal values are next to each other.

```c
long countDistinct(const long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 0 and 200; with no elements the answer is 0. `arr` points to at least `n` elements; use only the first `n`. Return the result in `x0`.

## Examples

```
countDistinct([1, 1, 2, 3, 3], 5)  returns 3
countDistinct([], 0)               returns 0
countDistinct([4], 1)              returns 1
countDistinct([-1, -1, -1], 3)     returns 1
countDistinct([1, 2, 3, 4], 4)     returns 4
```
