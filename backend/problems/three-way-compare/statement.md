Write the function `compareLongs`, which returns -1 if `a < b`, 0 if `a == b` and 1 if `a > b`, comparing them as signed `long`s. Beware of computing `a - b` and testing its sign: the subtraction can overflow.

```c
int compareLongs(long a, long b);
```

The arguments arrive as the calling convention places them: `a` in `x0` and `b` in `x1`. `a` and `b` are any `long`s. Return the result in `w0`.

## Examples

```
compareLongs(3, 7)                                       returns -1
compareLongs(7, 3)                                       returns 1
compareLongs(4, 4)                                       returns 0
compareLongs(-5, 5)                                      returns -1
compareLongs(-9223372036854775808, 9223372036854775807)  returns -1
```
