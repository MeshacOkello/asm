Write the function `floorLog2`, which returns ⌊log₂ n⌋: the position of the highest 1 bit of `n`, counting the lowest bit as position 0. For 1000, the highest bit is 512 = 2⁹, so the answer is 9.

```c
long floorLog2(long n);
```

`n` arrives in `x0`. `n` is between 1 and `LONG_MAX`. Return the result in `x0`.

## Examples

```
floorLog2(1)     returns 0
floorLog2(2)     returns 1
floorLog2(3)     returns 1
floorLog2(1024)  returns 10
floorLog2(1000)  returns 9
```
