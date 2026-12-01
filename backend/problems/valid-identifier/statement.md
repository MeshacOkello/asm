Write the function `isIdentifier`, which returns 1 if `s` is a valid C identifier and 0 otherwise. An identifier is non-empty; its first character is a letter (`a`–`z` or `A`–`Z`) or an underscore; and each later character is a letter, a digit or an underscore. Keywords such as `int` count as identifiers here.

```c
int isIdentifier(const char *s);
```

`s` arrives in `x0`. `s` holds at most 40 bytes, which may include any printable ASCII and UTF-8 letters such as `é` (not allowed in an identifier). Return the result in `w0`.

## Examples

```
isIdentifier("count")   returns 1
isIdentifier("_tmp1")   returns 1
isIdentifier("1st")     returns 0
isIdentifier("")        returns 0
isIdentifier("my-var")  returns 0
```
