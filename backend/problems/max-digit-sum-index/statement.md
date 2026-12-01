Write the function `maxDigitSumIndex`, which returns the index of the element among the first `n` of `arr` whose decimal digits add up to the most. The digits are those of the element's absolute value: -28 has digit sum 10. On a tie, return the smallest index. Write a helper that returns the digit sum of one number, and call it for each element.

```c
long maxDigitSumIndex(const long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 1 and 30. Elements are any `long`s, including `LONG_MIN`, whose absolute value 9223372036854775808 does not fit in a `long`: as an unsigned number it does, so negate and then divide with `udiv`. Return the result in `x0`.

## Examples

```
maxDigitSumIndex([12, 99, 5], 3)                  returns 1
maxDigitSumIndex([11, -28], 2)                    returns 1
maxDigitSumIndex([19, 91, 55], 3)                 returns 0
maxDigitSumIndex([0], 1)                          returns 0
maxDigitSumIndex([999, -9223372036854775808], 2)  returns 1
```
