Write the function `endsWith`, which returns 1 if the string `s` ends with the string `suffix`, and 0 otherwise. Every string ends with the empty string. A suffix longer than `s` cannot match. Find both lengths first, then compare the last bytes of `s` with `suffix`.

```c
int endsWith(const char *s, const char *suffix);
```

The arguments arrive as the calling convention places them: `s` in `x0` and `suffix` in `x1`. Each string holds at most 70 bytes. Return the result in `w0`.

## Examples

```
endsWith("filename.s", ".s")  returns 1
endsWith("filename.c", ".s")  returns 0
endsWith("abc", "")           returns 1
endsWith("", "")              returns 1
endsWith("s", "abc.s")        returns 0
```
