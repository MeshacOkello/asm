Write the function `parseHex`, which converts a string of hexadecimal digits to the 64-bit value it spells. Digits are `0`–`9` and `a`–`f` in either case, so "1A2b" is 0x1A2B. There is no `0x` prefix or sign. Each digit is worth 4 bits: shift the value left 4 and add the digit.

```c
long parseHex(const char *s);
```

`s` arrives in `x0`. `s` holds 1 to 16 digits. Return the bit pattern as a `long`: "ffffffffffffffff" is -1. Return the result in `x0`.

## Examples

```
parseHex("ff")                returns 255
parseHex("FF")                returns 255
parseHex("0")                 returns 0
parseHex("1A2b")              returns 6699
parseHex("ffffffffffffffff")  returns -1
```
