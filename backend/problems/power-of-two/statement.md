Write the function `isPowerOfTwo`, which returns 1 if `x` is a power of two (1, 2, 4, 8, …) and 0 otherwise. Zero and negative numbers are not powers of two, including `LONG_MIN`, even though only one of its bits is set.

```c
int isPowerOfTwo(long x);
```

`x` arrives in `x0`. `x` is any `long`. Return the result in `w0`.

## Examples

```
isPowerOfTwo(64)                    returns 1
isPowerOfTwo(0)                     returns 0
isPowerOfTwo(6)                     returns 0
isPowerOfTwo(1)                     returns 1
isPowerOfTwo(-9223372036854775808)  returns 0
```
