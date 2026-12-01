Write the function `reverseDigits`, which returns the number whose decimal digits are those of `n` in reverse order. Zeros at the end of `n` become leading zeros, which disappear: the reverse of 1200 is 21.

```c
long reverseDigits(long n);
```

`n` arrives in `x0`. `n` is between 0 and 10¹⁸ − 1, so the result fits in a `long`. Return the result in `x0`.

## Examples

```
reverseDigits(1234)  returns 4321
reverseDigits(1200)  returns 21
reverseDigits(0)     returns 0
reverseDigits(7)     returns 7
reverseDigits(102)   returns 201
```
