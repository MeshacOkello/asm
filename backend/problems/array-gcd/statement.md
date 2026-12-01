Write the function `arrayGcd`, which returns the greatest common divisor of the first `n` elements of `arr`: the largest positive number that divides all of them. Write a helper that returns gcd(a, b) by Euclid's algorithm, and fold it over the array: g = gcd(g, arr[i]), starting from g = 0 (gcd(0, x) is x). Signs do not matter: use absolute values.

```c
long arrayGcd(const long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 1 and 100, each element is between -10¹⁸ and 10¹⁸, and at least one of them is not 0. Return the result in `x0`.

## Examples

```
arrayGcd([12, 18, 24], 3)    returns 6
arrayGcd([6, 10, 15], 3)     returns 1
arrayGcd([42], 1)            returns 42
arrayGcd([-8, 12], 2)        returns 4
arrayGcd([0, 35, 0, 14], 4)  returns 7
```
