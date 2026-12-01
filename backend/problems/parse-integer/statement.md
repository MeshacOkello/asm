Write the function `parseInteger`, which converts a decimal string to a `long`, as `atol` does for well-formed input. The string is an optional `+` or `-` sign followed by one or more digits, with nothing before or after. Process the digits left to right: value = value × 10 + digit.

```c
long parseInteger(const char *s);
```

`s` arrives in `x0`. The value always fits in a `long`; `"-9223372036854775808"` is `LONG_MIN`. Leading zeros are allowed. Return the result in `x0`.

## Examples

```
parseInteger("123")  returns 123
parseInteger("-45")  returns -45
parseInteger("+7")   returns 7
parseInteger("0")    returns 0
parseInteger("-0")   returns 0
```
