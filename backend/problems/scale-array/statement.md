Write the function `scaleArray`, which multiplies each of the first `n` elements of `arr` by `factor`, in place.

```c
void scaleArray(long *arr, long n, long factor);
```

The arguments arrive as the calling convention places them: `arr` in `x0`, `n` in `x1` and `factor` in `x2`. `n` is between 0 and 250. `arr` points to at least `n` elements. Only the first `n` are yours: leave any elements after them unchanged. The products wrap around as `mul` does: keep only the low 64 bits. The function returns nothing.

## Examples

```
scaleArray([1, 2, 3], 3, 2)   arr becomes [2, 4, 6]
scaleArray([5, -6], 2, -1)    arr becomes [-5, 6]
scaleArray([], 0, 9)          changes nothing
scaleArray([4, 5, 6], 3, 0)   arr becomes [0, 0, 0]
scaleArray([1, 1, 1], 2, 10)  arr becomes [10, 10, 1]
```
