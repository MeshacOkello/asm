Write the function `countPrimes`, which returns how many prime numbers are less than or equal to `n`. Write a helper function `isPrime` that tests one number, testing divisors `d` while d·d ≤ k, and call it for every number from 2 to `n`. The loop's counter and total must survive each call, so keep them in callee-saved registers (and save those first).

```c
long countPrimes(long n);
```

`n` arrives in `x0`. `n` is between 0 and 100. Return the result in `x0`.

## Examples

```
countPrimes(10)  returns 4
countPrimes(0)   returns 0
countPrimes(1)   returns 0
countPrimes(2)   returns 1
countPrimes(30)  returns 10
```
