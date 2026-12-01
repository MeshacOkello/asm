Write the function `majorityElement`, which returns the value that fills more than half of the first `n` elements of `arr`. One pass is enough (the Boyer–Moore vote): keep a candidate and a count; an element equal to the candidate adds one, any other subtracts one, and when the count is 0 the next element becomes the candidate.

```c
long majorityElement(const long *arr, long n);
```

The arguments arrive as the calling convention places them: `arr` in `x0` and `n` in `x1`. `n` is between 1 and 200, and some value is guaranteed to occur more than n / 2 times. Return the result in `x0`.

## Examples

```
majorityElement([3, 3, 4], 3)        returns 3
majorityElement([1], 1)              returns 1
majorityElement([2, 1, 2, 1, 2], 5)  returns 2
majorityElement([-7, -7, 5, -7], 4)  returns -7
majorityElement([1, 9, 1, 9, 9], 5)  returns 9
```
