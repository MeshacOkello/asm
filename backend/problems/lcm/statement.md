Write the function `lcm`, which returns the least common multiple of `a` and `b`, the smallest positive number both divide. Write a helper function that computes gcd(a, b) with Euclid's algorithm, call it, and return a / gcd(a, b) × b. Dividing before multiplying matters: a × b itself can overflow even when the answer fits.

```c
long lcm(long a, long b);
```

The arguments arrive as the calling convention places them: `a` in `x0` and `b` in `x1`. `a` and `b` are between 1 and 10¹⁸, and their least common multiple is at most 10¹⁸. Return the result in `x0`.

## Examples

```
lcm(4, 6)   returns 12
lcm(7, 5)   returns 35
lcm(9, 9)   returns 9
lcm(1, 12)  returns 12
lcm(21, 7)  returns 21
```
