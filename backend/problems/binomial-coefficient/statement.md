Write the function `choose`, which returns the binomial coefficient C(n, k): the number of ways to choose `k` items from `n`. Computing n! / (k! (n − k)!) overflows long before the answer does. Instead build it up one factor at a time: after step `i` the running value is C(n − k + i, i), and multiplying by n − k + i and then dividing by `i` keeps it an exact integer.

```c
long choose(long n, long k);
```

The arguments arrive as the calling convention places them: `n` in `x0` and `k` in `x1`. `n` is between 0 and 60, and `k` is between 0 and `n`. With k replaced by min(k, n − k), every intermediate value of that loop fits in a `long`. Return the result in `x0`.

## Examples

```
choose(5, 2)    returns 10
choose(10, 0)   returns 1
choose(10, 10)  returns 1
choose(0, 0)    returns 1
choose(6, 3)    returns 20
```
