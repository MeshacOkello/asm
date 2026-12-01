Write the function `nextSamePopcount`, which returns the smallest number greater than `x` that has the same number of 1 bits. For 6 (110 in binary) that is 9 (1001). One way: find the lowest block of consecutive 1 bits, move its top bit up one place, and move the rest of the block down to bit 0.

```c
long nextSamePopcount(long x);
```

`x` arrives in `x0`. `x` is positive, and the answer is guaranteed to be at most `LONG_MAX`. Return the result in `x0`.

## Examples

```
nextSamePopcount(1)  returns 2
nextSamePopcount(3)  returns 5
nextSamePopcount(5)  returns 6
nextSamePopcount(6)  returns 9
nextSamePopcount(7)  returns 11
```
