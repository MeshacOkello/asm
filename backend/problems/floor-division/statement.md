Write the function `floorDiv`, which returns ⌊a / b⌋: the quotient rounded toward negative infinity. C's `/` and AArch64's `sdiv` round toward zero instead, so the two differ when the quotient is negative and not exact: ⌊-7 / 2⌋ is -4, but -7 / 2 is -3 in C.

```c
long floorDiv(long a, long b);
```

The arguments arrive as the calling convention places them: `a` in `x0` and `b` in `x1`. `b` is never 0, and the pair `a = LONG_MIN`, `b = -1` never occurs. Return the result in `x0`.

## Examples

```
floorDiv(7, 2)    returns 3
floorDiv(-7, 2)   returns -4
floorDiv(7, -2)   returns -4
floorDiv(-7, -2)  returns 3
floorDiv(-6, 3)   returns -2
```
