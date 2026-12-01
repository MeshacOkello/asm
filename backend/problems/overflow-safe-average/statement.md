Write the function `average`, which returns ⌊(a + b) / 2⌋, the average rounded toward negative infinity, for every pair of `long`s. Computing `a + b` first is not enough: the sum of two large `long`s does not fit in 64 bits.

```c
long average(long a, long b);
```

The arguments arrive as the calling convention places them: `a` in `x0` and `b` in `x1`. `a` and `b` are any `long`s. The result always fits in a `long`. Return the result in `x0`.

## Examples

```
average(4, 8)    returns 6
average(3, 4)    returns 3
average(-3, -4)  returns -4
average(-3, 4)   returns 0
average(-4, 3)   returns -1
```
