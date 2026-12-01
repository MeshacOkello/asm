Write the function `longestRun`, which returns the length of the longest block of consecutive equal elements among the first `n` elements of `arr`. In 1, 1, 2, 2, 2, 3 the longest block is the three 2s.

```c
long longestRun(const long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 0 and 200; with no elements the answer is 0. `arr` points to at least `n` elements; use only the first `n`. Return the result in `x0`.

## Examples

```
longestRun([1, 1, 2, 2, 2, 3], 6)  returns 3
longestRun([], 0)                  returns 0
longestRun([5], 1)                 returns 1
longestRun([1, 2, 3], 3)           returns 1
longestRun([4, 4, 1, 1, 1, 1], 6)  returns 4
```
