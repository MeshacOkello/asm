Write the function `isqrt`, which returns ⌊√n⌋: the largest `r` with r·r ≤ n.

```c
long isqrt(long n);
```

`n` arrives in `x0`. `n` is between 0 and 10¹⁸, so the answer is at most 10⁹. Trying every candidate in turn takes far too long for the largest inputs: search for the answer, for example by binary search or by deciding its bits from the highest down. Return the result in `x0`.

## Examples

```
isqrt(0)   returns 0
isqrt(1)   returns 1
isqrt(15)  returns 3
isqrt(16)  returns 4
isqrt(17)  returns 4
```
