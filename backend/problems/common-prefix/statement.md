Write the function `commonPrefixLength`, which returns how many bytes at the start of `a` and `b` are the same: the length of their longest common prefix. "flower" and "flow" share 4; "dog" and "racecar" share none. Count bytes: `é` and `è` share their first byte.

```c
long commonPrefixLength(const char *a, const char *b);
```

The arguments arrive as the calling convention places them: `a` in `x0` and `b` in `x1`. Each string holds at most 70 bytes. Return the result in `x0`.

## Examples

```
commonPrefixLength("flower", "flow")  returns 4
commonPrefixLength("dog", "racecar")  returns 0
commonPrefixLength("same", "same")    returns 4
commonPrefixLength("", "abc")         returns 0
commonPrefixLength("abc", "abd")      returns 2
```
