Write the function `countChar`, which returns how many bytes of the string `s` are equal to `c`. Count bytes, not characters: in UTF-8, `é` is the two bytes 0xC3 0xA9, and searching for 0xC3 finds it.

```c
long countChar(const char *s, long c);
```

The arguments arrive as the calling convention places them: `s` in `x0` and `c` in `x1`. `c` is between 1 and 255. Compare it with each byte read as **unsigned**, so 0xC3 is 195, not -61. Return the result in `x0`.

## Examples

```
countChar("hello", 108)         returns 2
countChar("", 97)               returns 0
countChar("aaa", 97)            returns 3
countChar("Hello", 104)         returns 0
countChar("h\xc3\xa9llo", 195)  returns 1
```
