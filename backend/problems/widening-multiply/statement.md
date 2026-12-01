Write the function `widenMultiply`, which returns the exact product of two 32-bit `int`s as a 64-bit `long`. The product of two `int`s can need up to 64 bits, so multiplying in 32-bit registers is not enough.

```c
long widenMultiply(int a, int b);
```

The arguments arrive as the calling convention places them: `a` in `w0` and `b` in `w1`. `a` and `b` are any `int`s. The calling convention only guarantees the low 32 bits of an `int` argument: read them from `w0` and `w1`, and sign-extend them (or use an instruction that does). Return the result in `x0`.

## Examples

```
widenMultiply(6, 7)            returns 42
widenMultiply(-6, 7)           returns -42
widenMultiply(0, -2147483648)  returns 0
widenMultiply(65536, 65536)    returns 4294967296
widenMultiply(-1, -1)          returns 1
```
