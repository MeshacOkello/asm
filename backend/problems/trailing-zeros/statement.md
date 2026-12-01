Write the function `trailingZeros`, which returns the number of 0 bits below the lowest 1 bit of `x`. For 12, which is 1100 in binary, that is 2. Zero has no 1 bit, so the answer for 0 is all 64 bits.

```c
long trailingZeros(long x);
```

`x` arrives in `x0`. `x` is any `long`. Return the result in `x0`.

## Examples

```
trailingZeros(8)                     returns 3
trailingZeros(1)                     returns 0
trailingZeros(12)                    returns 2
trailingZeros(0)                     returns 64
trailingZeros(-9223372036854775808)  returns 63
```
