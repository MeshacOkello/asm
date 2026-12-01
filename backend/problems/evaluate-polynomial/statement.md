Write the function `evaluatePolynomial`, which returns coeffs[0] + coeffs[1]·x + coeffs[2]·x² + … + coeffs[n−1]·xⁿ⁻¹. Horner's rule needs one multiplication per coefficient: start from the highest coefficient, and repeatedly multiply by `x` and add the next lower one.

```c
long evaluatePolynomial(const long *coeffs, long n, long x);
```

The arguments arrive as the calling convention places them: `coeffs` in `x0`, `n` in `x1` and `x` in `x2`. `n` is between 0 and 64; with no coefficients the value is 0. `coeffs` points to at least `n` elements; use only the first `n`. The arithmetic wraps around as `mul` and `add` do: keep only the low 64 bits of every result. Return the result in `x0`.

## Examples

```
evaluatePolynomial([1, 2, 3], 3, 2)   returns 17
evaluatePolynomial([5], 1, 100)       returns 5
evaluatePolynomial([], 0, 7)          returns 0
evaluatePolynomial([0, 1], 2, -3)     returns -3
evaluatePolynomial([2, 0, 1], 3, -2)  returns 6
```
