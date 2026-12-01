Write the function `median3`, which returns the middle value of `a`, `b` and `c`: the one that would be second if the three were sorted. Values may repeat; the median of 5, 5 and 1 is 5.

```c
long median3(long a, long b, long c);
```

The arguments arrive as the calling convention places them: `a` in `x0`, `b` in `x1` and `c` in `x2`. The arguments are any signed `long`s. Return the result in `x0`.

## Examples

```
median3(1, 2, 3)     returns 2
median3(3, 1, 2)     returns 2
median3(5, 5, 1)     returns 5
median3(-1, -5, -3)  returns -3
median3(7, 7, 7)     returns 7
```
