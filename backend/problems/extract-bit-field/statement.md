Write the function `extractBits`, which returns the `len`-bit field of `x` that starts at bit `pos` (bit 0 is the lowest), moved down to bit 0 and zero-extended. For example, bits 4 to 7 of 0xF0 are 1111, so `extractBits(0xF0, 4, 4)` is 15.

```c
long extractBits(long x, long pos, long len);
```

The arguments arrive as the calling convention places them: `x` in `x0`, `pos` in `x1` and `len` in `x2`. `len` is between 1 and 64, `pos` is at least 0, and `pos + len` is at most 64. When `len` is 64 the whole of `x` is the field. Watch out: AArch64 register shifts use only the low 6 bits of the shift amount, so shifting by 64 is the same as shifting by 0. Return the result in `x0`.

## Examples

```
extractBits(240, 4, 4)        returns 15
extractBits(44, 2, 3)         returns 3
extractBits(-1, 0, 64)        returns -1
extractBits(-1, 60, 4)        returns 15
extractBits(305419896, 8, 8)  returns 86
```
