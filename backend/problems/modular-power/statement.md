Write the function `modPow`, which returns baseᵉˣᵖ mod `mod`. `exp` can be as large as 10¹⁸, so multiplying `exp` times is far too slow: use repeated squaring, which looks at the bits of `exp` one at a time. Reduce modulo `mod` after every multiplication so the numbers stay small.

```c
long modPow(long base, long exp, long mod);
```

The arguments arrive as the calling convention places them: `base` in `x0`, `exp` in `x1` and `mod` in `x2`. `base` and `exp` are between 0 and 10¹⁸, and `mod` is between 1 and 2³¹ − 1, so the product of two numbers below `mod` fits in a `long`. Any power mod 1 is 0, and base⁰ is 1 (so 0⁰ mod m is 1 mod m). Return the result in `x0`.

## Examples

```
modPow(2, 10, 1000)  returns 24
modPow(3, 0, 7)      returns 1
modPow(5, 3, 13)     returns 8
modPow(10, 9, 1)     returns 0
modPow(0, 0, 5)      returns 1
```
