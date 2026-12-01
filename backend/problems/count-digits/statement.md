Write the function `countDigits`, which returns how many decimal digits `n` has, ignoring its sign. Zero has one digit.

```c
long countDigits(long n);
```

`n` arrives in `x0`. `n` is any `long`, including `LONG_MIN`, which has 19 digits. Return the result in `x0`.

## Examples

```
countDigits(12345)                 returns 5
countDigits(-907)                  returns 3
countDigits(0)                     returns 1
countDigits(9)                     returns 1
countDigits(-9223372036854775808)  returns 19
```
