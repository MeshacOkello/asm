Write the function `clampToByte`, which limits an `int` to the range of an unsigned byte: it returns 0 if `x` is negative, 255 if `x` is greater than 255, and `x` otherwise. Image code does this to keep a computed pixel value in range.

```c
int clampToByte(int x);
```

`x` arrives in `w0`. `x` is any `int`. Return the result in `w0`.

## Examples

```
clampToByte(100)  returns 100
clampToByte(-5)   returns 0
clampToByte(300)  returns 255
clampToByte(0)    returns 0
clampToByte(255)  returns 255
```
