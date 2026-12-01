Write the function `modInverse`, which returns the `x` between 0 and m − 1 with a·x mod m = 1. Use the extended Euclidean algorithm, as a recursive helper that returns **two** values, `x` in `x0` and `y` in `x1`, with a·x + b·y = gcd(a, b): when b is 0, they are 1 and 0; otherwise call the helper on (b, a % b) to get x′ and y′, and return y′ and x′ − (a / b)·y′. The helper's `x` for (a, m) is the inverse, once moved into the range 0 to m − 1.

```c
long modInverse(long a, long m);
```

The arguments arrive as the calling convention places them: `a` in `x0` and `m` in `x1`. `m` is between 2 and 10⁹, `a` is between 1 and m − 1, and gcd(a, m) is 1, so the inverse exists. The helper's `x` can be negative. Return the result in `x0`.

## Examples

```
modInverse(3, 7)    returns 5
modInverse(1, 2)    returns 1
modInverse(7, 40)   returns 23
modInverse(6, 7)    returns 6
modInverse(10, 17)  returns 12
```
