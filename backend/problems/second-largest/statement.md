Write the function `secondLargest`, which returns the largest value among the first `n` elements of `arr` that is strictly smaller than their maximum. Repeats of the maximum do not count: the second largest of 5, 5, 3 is 3.

```c
long secondLargest(const long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 2 and 150, and those elements hold at least two different values. `arr` points to at least `n` elements; use only the first `n`. Elements are signed `long`s. Return the result in `x0`.

## Examples

```
secondLargest([3, 5, 1], 3)                  returns 3
secondLargest([5, 5, 3], 3)                  returns 3
secondLargest([-1, -2], 2)                   returns -2
secondLargest([1, 2, 2, 2], 4)               returns 1
secondLargest([-9223372036854775808, 0], 2)  returns -9223372036854775808
```
