Write the function `popCount`, which returns the number of bits that are 1 in `x`'s 64-bit two's complement representation. -1 has all 64 bits set.

```c
long popCount(long x);
```

`x` arrives in `x0`. `x` is any `long`. Return the result in `x0`.

## Examples

```
popCount(0)                     returns 0
popCount(7)                     returns 3
popCount(-1)                    returns 64
popCount(-9223372036854775808)  returns 1
popCount(255)                   returns 8
```
