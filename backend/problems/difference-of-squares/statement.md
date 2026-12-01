Write the function `squareDiff`, which returns a² − b².

```c
long squareDiff(long a, long b);
```

The arguments arrive as the calling convention places them: `a` in `x0` and `b` in `x1`. Both arguments are between -(2³¹ − 1) and 2³¹ − 1, so each square fits in a `long`. Return the result in `x0`.

## Examples

```
squareDiff(5, 3)           returns 16
squareDiff(3, 5)           returns -16
squareDiff(0, 0)           returns 0
squareDiff(-7, 2)          returns 45
squareDiff(100000, 99999)  returns 199999
```
