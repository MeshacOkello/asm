`matrix` holds an `n`×`n` matrix in row-major order: the element in row `i`, column `j` is `matrix[i*n + j]`. Write the function `transpose`, which transposes it in place, so that afterwards the element in row `i`, column `j` is the one that was in row `j`, column `i`. Swap each element above the diagonal with its mirror image below it, once.

```c
void transpose(long *matrix, long n);
```

The arguments arrive as the calling convention places them: `matrix` in `x0` and `n` in `x1`. `n` is between 0 and 16, and `matrix` has exactly n·n elements. The function returns nothing.

## Examples

```
transpose([1, 2, 3, 4], 2)                 matrix becomes [1, 3, 2, 4]
transpose([1, 2, 3, 4, 5, 6, 7, 8, 9], 3)  matrix becomes [1, 4, 7, 2, 5, 8, 3, 6, 9]
transpose([], 0)                           changes nothing
transpose([42], 1)                         changes nothing
transpose([1, 7, 7, 1], 2)                 changes nothing
```
