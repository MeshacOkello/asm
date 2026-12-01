Write the function `fibonacci`, which returns the Fibonacci number F(n), computed with a loop. F(0) = 0, F(1) = 1, and every later number is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8, 13, …

```c
long fibonacci(long n);
```

`n` arrives in `x0`. `n` is between 0 and 92; F(92) is the largest Fibonacci number that fits in a `long`. Return the result in `x0`.

## Examples

```
fibonacci(0)   returns 0
fibonacci(1)   returns 1
fibonacci(2)   returns 1
fibonacci(10)  returns 55
fibonacci(50)  returns 12586269025
```
