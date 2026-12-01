Write the function `histogram`, which counts how often each value occurs among the first `n` elements of `data`. Every one of those values is between 0 and k − 1; afterwards `counts[v]` must hold the number of times `v` occurs, for every `v` from 0 to k − 1. `counts` starts out holding garbage, so set every entry, including those for values that never occur.

```c
void histogram(const long *data, long n, long *counts, long k);
```

The arguments arrive as the calling convention places them: `data` in `x0`, `n` in `x1`, `counts` in `x2` and `k` in `x3`. `n` is between 0 and 200, and `k` between 1 and 64. `counts` has exactly `k` elements. `data` points to at least `n` elements; count only the first `n`, and do not change `data`. The function returns nothing.

## Examples

```
histogram([0, 1, 1, 2, 1], 5, [0, 0, 0], 3)  counts becomes [1, 3, 1]
histogram([2, 2], 2, [7, -1, 99, 5], 4)      counts becomes [0, 0, 2, 0]
histogram([], 0, [3, 3], 2)                  counts becomes [0, 0]
histogram([0, 0, 0], 3, [-5], 1)             counts becomes [3]
histogram([1, 0, 1, 1], 2, [0, 0], 2)        counts becomes [1, 1]
```
