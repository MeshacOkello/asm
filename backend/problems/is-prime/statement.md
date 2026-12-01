Write the function `isPrime`, which returns 1 if `n` is a prime number and 0 otherwise. A prime is a number greater than 1 whose only divisors are 1 and itself.

```c
int isPrime(long n);
```

`n` arrives in `x0`. `n` is between 0 and 250,000. Testing divisors `d` only while d·d ≤ n is enough, and fast enough. Return the result in `w0`.

## Examples

```
isPrime(2)   returns 1
isPrime(1)   returns 0
isPrime(15)  returns 0
isPrime(97)  returns 1
isPrime(0)   returns 0
```
