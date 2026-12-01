Write the function `removeValue`, which removes every element equal to `value` from the first `n` elements of `arr`, moving the elements that remain to the front without changing their order, and returns `m`, how many remain. Afterwards `arr[0]` through `arr[m − 1]` are the kept elements. Leave `arr[m]` through `arr[n − 1]` exactly as they were: walking the array with a read index and a write index never touches them.

```c
long removeValue(long *arr, long n, long value);
```

The arguments arrive as the calling convention places them: `arr` in `x0`, `n` in `x1` and `value` in `x2`. `n` is between 0 and 200. `arr` points to at least `n` elements. Only the first `n` are yours: leave any elements after them unchanged. Return the result in `x0`.

## Examples

```
removeValue([2, 1, 2, 3, 2], 5, 2)  returns 2, arr becomes [1, 3, 2, 3, 2]
removeValue([1, 2, 3], 3, 9)        returns 3
removeValue([4, 4, 4], 3, 4)        returns 0
removeValue([], 0, 1)               returns 0
removeValue([5, 0, 6, 0, 7], 5, 0)  returns 3, arr becomes [5, 6, 7, 0, 7]
```
