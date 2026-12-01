Write the function `insertBits`, which returns `x` with its `len`-bit field starting at bit `pos` replaced by the low `len` bits of `field`. Every other bit of `x` is unchanged, and any bits of `field` above the low `len` are ignored.

```c
long insertBits(long x, long field, long pos, long len);
```

The arguments arrive as the calling convention places them: `x` in `x0`, `field` in `x1`, `pos` in `x2` and `len` in `x3`. `len` is between 1 and 64, `pos` is at least 0, and `pos + len` is at most 64. AArch64 register shifts use only the low 6 bits of the shift amount, so shifting by 64 is the same as shifting by 0. Return the result in `x0`.

## Examples

```
insertBits(0, 5, 4, 3)      returns 80
insertBits(255, 0, 0, 4)    returns 240
insertBits(0, 255, 8, 4)    returns 3840
insertBits(-1, 0, 0, 64)    returns 0
insertBits(4660, 10, 4, 4)  returns 4772
```
