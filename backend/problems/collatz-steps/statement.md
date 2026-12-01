Write the function `collatzSteps`, which counts the steps the Collatz process takes to reach 1 from `n`. At each step, an even number is halved and an odd number `m` becomes 3m + 1. Starting from 6 the numbers are 6, 3, 10, 5, 16, 8, 4, 2, 1: eight steps.

```c
long collatzSteps(long n);
```

`n` arrives in `x0`. `n` is between 1 and 100,000. Starting at 1 takes no steps. Return the result in `x0`.

## Examples

```
collatzSteps(1)   returns 0
collatzSteps(2)   returns 1
collatzSteps(6)   returns 8
collatzSteps(27)  returns 111
collatzSteps(7)   returns 16
```
