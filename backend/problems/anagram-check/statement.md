Write the function `isAnagram`, which returns 1 if `b` is a rearrangement of `a`, using each letter exactly as many times, and 0 otherwise. "listen" and "silent" are anagrams; "aab" and "abb" are not. Keep 26 counters in an array on the stack: add one for each letter of `a`, subtract one for each letter of `b`, and check that every counter ends at 0.

```c
int isAnagram(const char *a, const char *b);
```

The arguments arrive as the calling convention places them: `a` in `x0` and `b` in `x1`. Both strings hold only lowercase letters `a`–`z`, at most 200 of them. Restore `sp` before you return. Return the result in `w0`.

## Examples

```
isAnagram("listen", "silent")  returns 1
isAnagram("apple", "papel")    returns 1
isAnagram("rat", "car")        returns 0
isAnagram("", "")              returns 1
isAnagram("ab", "abb")         returns 0
```
