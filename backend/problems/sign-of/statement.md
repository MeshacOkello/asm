Write the function `signOf`, which returns -1 if `n` is negative, 0 if it is zero and 1 if it is positive.

```c
long signOf(long n);
```

`n` arrives in `x0`. `n` is any `long`. Return the result in `x0`.

## Examples

```
signOf(42)                    returns 1
signOf(-42)                   returns -1
signOf(0)                     returns 0
signOf(-9223372036854775808)  returns -1
signOf(9223372036854775807)   returns 1
```
