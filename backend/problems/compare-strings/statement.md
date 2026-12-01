Write the function `compareStrings`, which compares two strings in dictionary order, byte by byte, as `strcmp` does, but always returns exactly -1, 0 or 1. Find the first position where the strings differ: if the byte of `a` is smaller there, return -1; if larger, 1. A string that is a prefix of the other is smaller ("abc" < "abcd"), and equal strings give 0.

```c
int compareStrings(const char *a, const char *b);
```

The arguments arrive as the calling convention places them: `a` in `x0` and `b` in `x1`. Compare bytes as **unsigned** values, so 0xC3 (the first byte of `é`) is greater than every ASCII byte. Each string holds at most 50 bytes. Return the result in `w0`.

## Examples

```
compareStrings("apple", "banana")  returns -1
compareStrings("pear", "peach")    returns 1
compareStrings("same", "same")     returns 0
compareStrings("abc", "abcd")      returns -1
compareStrings("", "")             returns 0
```
