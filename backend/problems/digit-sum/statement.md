Write the function `digitSum`, which returns the sum of the decimal digits of `n`. For example, the digits of 1234 add up to 10.

```c
long digitSum(long n);
```

`n` arrives in `x0`. `n` is between 0 and `LONG_MAX`. Return the result in `x0`.

## Examples

```
digitSum(1234)                 returns 10
digitSum(0)                    returns 0
digitSum(9)                    returns 9
digitSum(1000)                 returns 1
digitSum(9223372036854775807)  returns 88
```
