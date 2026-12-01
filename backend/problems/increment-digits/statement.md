A number is stored as an array of decimal digits, one per element, **most significant digit first**: 1, 2, 9 is 129. Write the function `incrementDigits`, which adds one to the number in place, carrying as needed (129 becomes 1, 3, 0), and returns the carry out of the most significant digit: 1 if every digit was 9 (they all become 0), and 0 otherwise.

```c
long incrementDigits(long *digits, long n);
```

The arguments arrive as the calling convention places them: `digits` in `x0` and `n` in `x1`. `n` is between 1 and 60, and each of the first `n` elements is between 0 and 9. `digits` points to at least `n` elements; leave any elements after the first `n` unchanged. Return the result in `x0`.

## Examples

```
incrementDigits([1, 2, 9], 3)  returns 0, digits becomes [1, 3, 0]
incrementDigits([4, 5], 2)     returns 0, digits becomes [4, 6]
incrementDigits([9, 9, 9], 3)  returns 1, digits becomes [0, 0, 0]
incrementDigits([9], 1)        returns 1, digits becomes [0]
incrementDigits([0], 1)        returns 0, digits becomes [1]
```
