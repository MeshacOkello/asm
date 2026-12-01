Write the function `nextPowerOfTwo`, which returns the smallest power of two that is greater than or equal to `n`. A power of two is returned unchanged.

```c
long nextPowerOfTwo(long n);
```

`n` arrives in `x0`. `n` is between 1 and 2⁶², so the answer fits in a `long`. Return the result in `x0`.

## Examples

```
nextPowerOfTwo(5)     returns 8
nextPowerOfTwo(8)     returns 8
nextPowerOfTwo(1)     returns 1
nextPowerOfTwo(2)     returns 2
nextPowerOfTwo(1000)  returns 1024
```
