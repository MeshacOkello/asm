Write the function `remainderOf`, which returns `a % b` as C computes it. C's division truncates toward zero, so the remainder has the sign of `a` (or is 0), and `a == (a / b) * b + a % b`.

```c
long remainderOf(long a, long b);
```

The arguments arrive as the calling convention places them: `a` in `x0` and `b` in `x1`. `b` is never 0, and the pair `a = LONG_MIN`, `b = -1` never occurs. Return the result in `x0`.

## Examples

```
remainderOf(17, 5)    returns 2
remainderOf(-17, 5)   returns -2
remainderOf(17, -5)   returns 2
remainderOf(-17, -5)  returns -2
remainderOf(20, 5)    returns 0
```
