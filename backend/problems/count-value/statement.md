Write the function `countValue`, which returns how many of the first `n` elements of `arr` are equal to `value`.

```c
long countValue(const long *arr, long n, long value);
```

The arguments arrive as the calling convention places them: `arr` in `x0`, `n` in `x1` and `value` in `x2`. `n` is between 0 and 200. `arr` points to at least `n` elements; use only the first `n`. Return the result in `x0`.

## Examples

```
countValue([1, 2, 1, 3, 1], 5, 1)  returns 3
countValue([], 0, 5)               returns 0
countValue([4, 4], 2, 5)           returns 0
countValue([-1, -1, 0], 3, -1)     returns 2
countValue([7, 7, 7, 7], 3, 7)     returns 3
```
