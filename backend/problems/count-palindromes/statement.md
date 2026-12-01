Write the function `countPalindromes`, which returns how many integers from `lo` to `hi`, inclusive, read the same forward and backward in decimal: 7, 33 and 12321 do, 10 does not. Write a helper that tests one number, by reversing its digits and comparing, and call it for each number in the range.

```c
long countPalindromes(long lo, long hi);
```

The arguments arrive as the calling convention places them: `lo` in `x0` and `hi` in `x1`. `lo` and `hi` are between 0 and 10⁹, with `lo` ≤ `hi` and `hi − lo` at most 60. Every single-digit number, including 0, is a palindrome. Return the result in `x0`.

## Examples

```
countPalindromes(1, 30)     returns 11
countPalindromes(121, 121)  returns 1
countPalindromes(123, 130)  returns 0
countPalindromes(0, 0)      returns 1
countPalindromes(0, 9)      returns 10
```
