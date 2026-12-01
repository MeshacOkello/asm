Write the function `minIndex`, which returns the index of the smallest of the first `n` elements of `arr`. If the smallest value occurs more than once, return the index of its **first** occurrence.

```c
long minIndex(const long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 1 and 200. `arr` points to at least `n` elements; use only the first `n`. Elements are signed `long`s. Return the result in `x0`.

## Examples

```
minIndex([3, 1, 2], 3)        returns 1
minIndex([5], 1)              returns 0
minIndex([2, 1, 1, 3], 4)     returns 1
minIndex([-1, 5, -9, -9], 4)  returns 2
minIndex([7, 8, 9, 1], 3)     returns 0
```
