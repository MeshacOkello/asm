Write the function `countMultiples`, which returns how many integers from `lo` to `hi`, inclusive, are divisible by `k`. The range can hold 2·10¹⁸ numbers, far too many to test one at a time: count the multiples up to `hi` and subtract those below `lo`, taking care with negative numbers.

```c
long countMultiples(long lo, long hi, long k);
```

The arguments arrive as the calling convention places them: `lo` in `x0`, `hi` in `x1` and `k` in `x2`. `lo` and `hi` are between -10¹⁸ and 10¹⁸ with `lo` ≤ `hi`, and `k` is between 1 and 10¹⁸. Zero is a multiple of every `k`. Return the result in `x0`.

## Examples

```
countMultiples(1, 10, 3)    returns 3
countMultiples(-10, 10, 5)  returns 5
countMultiples(7, 7, 7)     returns 1
countMultiples(8, 13, 7)    returns 0
countMultiples(-7, -1, 2)   returns 3
```
