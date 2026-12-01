Write the function `quadratic`, which evaluates the polynomial a·x² + b·x + c at `x`.

```c
long quadratic(long a, long b, long c, long x);
```

The arguments arrive as the calling convention places them: `a` in `x0`, `b` in `x1`, `c` in `x2` and `x` in `x3`. Every argument is between -10⁶ and 10⁶, so the value and every partial result fit in a `long`. Return the result in `x0`.

## Examples

```
quadratic(1, 0, 0, 5)     returns 25
quadratic(2, -3, 1, 4)    returns 21
quadratic(0, 0, 7, 123)   returns 7
quadratic(-1, 2, -3, -2)  returns -11
quadratic(1, 1, 1, 0)     returns 1
```
