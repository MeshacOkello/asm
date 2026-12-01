Write the function `distanceSquared`, which returns the square of the distance between the points (x1, y1) and (x2, y2): (x2 − x1)² + (y2 − y1)². Write a helper function `square` and call it twice. Remember that the helper may change any caller-saved register, including `x1` through `x3`: whatever you still need after a call must be in a callee-saved register or on the stack.

```c
long distanceSquared(long x1, long y1, long x2, long y2);
```

The arguments arrive as the calling convention places them: `x1` in `x0`, `y1` in `x1`, `x2` in `x2` and `y2` in `x3`. Every coordinate is between -10⁹ and 10⁹, so the result fits in a `long`. Return the result in `x0`.

## Examples

```
distanceSquared(0, 0, 3, 4)     returns 25
distanceSquared(5, -5, 5, -5)   returns 0
distanceSquared(-1, -1, 2, 3)   returns 25
distanceSquared(7, 2, 1, 2)     returns 36
distanceSquared(0, 10, 0, -10)  returns 400
```
