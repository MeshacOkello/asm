Write the function `findSubstring`, which returns the index of the first place `pattern` occurs in `text`, or -1 if it does not occur, as `strstr` would find it. The empty pattern occurs at index 0. Try each starting position in turn and compare the pattern there byte by byte.

```c
long findSubstring(const char *text, const char *pattern);
```

The arguments arrive as the calling convention places them: `text` in `x0` and `pattern` in `x1`. `text` holds at most 100 bytes and `pattern` at most 8. Return the result in `x0`.

## Examples

```
findSubstring("hello world", "world")  returns 6
findSubstring("hello", "xyz")          returns -1
findSubstring("abc", "")               returns 0
findSubstring("", "a")                 returns -1
findSubstring("aaab", "ab")            returns 2
```
