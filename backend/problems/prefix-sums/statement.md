Write the function `prefixSums`, which replaces each of the first `n` elements of `arr` with the sum of itself and every element before it: afterwards `arr[i]` holds the old arr[0] + … + arr[i].

```c
void prefixSums(long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 0 and 250. `arr` points to at least `n` elements. Only the first `n` are yours: leave any elements after them unchanged. Each element is between -2⁵⁴ and 2⁵⁴, so every sum fits in a `long`. The function returns nothing.

## Examples

```
prefixSums([1, 2, 3, 4], 4)    arr becomes [1, 3, 6, 10]
prefixSums([], 0)              changes nothing
prefixSums([5], 1)             changes nothing
prefixSums([3, -3, 3, -3], 4)  arr becomes [3, 0, 3, 0]
prefixSums([1, 1, 1, 1], 3)    arr becomes [1, 2, 3, 1]
```
