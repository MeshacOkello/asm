Write the function `countWords`, which returns the number of words in `s`. A word is a run of one or more characters that are not whitespace; whitespace is a space, a tab (`\t`) or a newline (`\n`). Words can be separated by several whitespace characters, and the string can start or end with whitespace.

```c
long countWords(const char *s);
```

`s` arrives in `x0`. `s` holds at most 500 bytes. Return the result in `x0`.

## Examples

```
countWords("hello world")      returns 2
countWords("")                 returns 0
countWords("   ")              returns 0
countWords("  two  words  ")   returns 2
countWords("one\ttwo\nthree")  returns 3
```
