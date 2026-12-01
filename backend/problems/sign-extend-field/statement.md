Write the function `signExtend`, which reads the low `bits` bits of `x` as a two's complement number of that width and returns its value as a `long`. The highest of those bits is the sign bit: 0xF5 read as 8 bits is -11. Bits of `x` above the low `bits` are ignored.

```c
long signExtend(long x, long bits);
```

The arguments arrive as the calling convention places them: `x` in `x0` and `bits` in `x1`. `bits` is between 1 and 64. Return the result in `x0`.

## Examples

```
signExtend(255, 8)  returns -1
signExtend(127, 8)  returns 127
signExtend(128, 8)  returns -128
signExtend(501, 8)  returns -11
signExtend(5, 64)   returns 5
```
