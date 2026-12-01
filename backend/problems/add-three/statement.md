Write the function `addThree`, which returns the sum of its three arguments.

```c
long addThree(long a, long b, long c);
```

The arguments arrive as the calling convention places them: `a` in `x0`, `b` in `x1` and `c` in `x2`. Each argument is between -2⁶¹ and 2⁶¹, so the sum always fits in a `long`. Return the result in `x0`.

## Examples

```
addThree(1, 2, 3)                                      returns 6
addThree(5, -12, 4)                                    returns -3
addThree(0, 0, 0)                                      returns 0
addThree(1000000000000, 2000000000000, 3000000000000)  returns 6000000000000
addThree(-1, -1, -1)                                   returns -3
```
