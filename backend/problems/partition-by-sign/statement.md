Write the function `partitionBySign`, which rearranges the first `n` elements of `arr` so that the negative numbers come first, then the zeros, then the positive numbers. Each group keeps the order its elements had: [3, -1, 0, -2, 5] becomes [-1, -2, 0, 3, 5]. Keeping that order in place is awkward; it is simpler to copy the elements, group by group, into a scratch array on the stack, then copy them back.

```c
void partitionBySign(long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 0 and 64, so a scratch array needs at most 512 bytes. `arr` points to at least `n` elements. Only the first `n` are yours: leave any elements after them unchanged. Restore `sp` before you return. The function returns nothing.

## Examples

```
partitionBySign([3, -1, 0, -2, 5], 5)     arr becomes [-1, -2, 0, 3, 5]
partitionBySign([-3, 0, 4], 3)            changes nothing
partitionBySign([4, 0, -3], 3)            arr becomes [-3, 0, 4]
partitionBySign([], 0)                    changes nothing
partitionBySign([2, 1, -2, -1, 0, 0], 6)  arr becomes [-2, -1, 0, 0, 2, 1]
```
