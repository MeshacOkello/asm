Write the function `gcd`, which returns the greatest common divisor of `a` and `b` with Euclid's algorithm: while `b` is not 0, replace (`a`, `b`) with (`b`, `a % b`); then `a` is the answer.

```c
long gcd(long a, long b);
```

The arguments arrive as the calling convention places them: `a` in `x0` and `b` in `x1`. `a` and `b` are between 0 and `LONG_MAX`, and are not both 0. gcd(a, 0) is a. Repeated subtraction instead of the remainder is far too slow for the largest inputs. Return the result in `x0`.

## Examples

```
gcd(12, 18)  returns 6
gcd(17, 5)   returns 1
gcd(0, 9)    returns 9
gcd(9, 0)    returns 9
gcd(48, 48)  returns 48
```
