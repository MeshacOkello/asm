Write the function `dotProduct`, which returns a[0]·b[0] + a[1]·b[1] + … + a[n−1]·b[n−1].

```c
long dotProduct(const long *a, const long *b, long n);
```

The arguments arrive as the calling convention places them: `a` in `x0`, `b` in `x1` and `n` in `x2`. `n` is between 0 and 250. `a` and `b` each point to at least `n` elements; use only the first `n` of each. Every element is between -2²⁶ and 2²⁶, so the result fits in a `long`. Return the result in `x0`.

## Examples

```
dotProduct([1, 2, 3], [4, 5, 6], 3)  returns 32
dotProduct([], [], 0)                returns 0
dotProduct([-1, 2], [3, -4], 2)      returns -11
dotProduct([7], [6], 1)              returns 42
dotProduct([1, 1, 9], [1, 1, 9], 2)  returns 2
```
