Write the function `clamp`, which returns `x` limited to the range from `lo` to `hi`: `lo` if `x` is below it, `hi` if `x` is above it, and `x` itself otherwise.

```c
long clamp(long x, long lo, long hi);
```

The arguments arrive as the calling convention places them: `x` in `x0`, `lo` in `x1` and `hi` in `x2`. `lo` is less than or equal to `hi`. All three are signed `long`s. Return the result in `x0`.

## Examples

```
clamp(5, 0, 10)        returns 5
clamp(-3, 0, 10)       returns 0
clamp(15, 0, 10)       returns 10
clamp(7, 7, 7)         returns 7
clamp(-50, -100, -10)  returns -50
```
