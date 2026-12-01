Write the function `reverseArray`, which reverses the order of the first `n` elements of `arr` in place: the first element swaps with the last, the second with the second-to-last, and so on.

```c
void reverseArray(long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 0 and 250. `arr` points to at least `n` elements. Only the first `n` are yours: leave any elements after them unchanged. The function returns nothing.

## Examples

```
reverseArray([1, 2, 3], 3)      arr becomes [3, 2, 1]
reverseArray([1, 2, 3, 4], 4)   arr becomes [4, 3, 2, 1]
reverseArray([], 0)             changes nothing
reverseArray([7], 1)            changes nothing
reverseArray([1, 2, 3, 99], 3)  arr becomes [3, 2, 1, 99]
```
