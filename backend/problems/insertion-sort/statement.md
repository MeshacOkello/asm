Write the function `sortArray`, which sorts the first `n` elements of `arr` into nondecreasing order, in place. Insertion sort is a good fit: take each element in turn and shift the larger elements before it one place right until its spot opens up.

```c
void sortArray(long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 0 and 32. `arr` points to at least `n` elements. Only the first `n` are yours: leave any elements after them unchanged. Compare elements as signed numbers. The function returns nothing.

## Examples

```
sortArray([3, 1, 2], 3)         arr becomes [1, 2, 3]
sortArray([5, 1, 5, 1, 3], 5)   arr becomes [1, 1, 3, 5, 5]
sortArray([], 0)                changes nothing
sortArray([7], 1)               changes nothing
sortArray([-1, -10, 0, 10], 4)  arr becomes [-10, -1, 0, 10]
```
