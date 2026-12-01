In the binary reflected Gray code, the code for `n` is `n ^ (n >> 1)` (with a logical shift), so consecutive numbers have codes that differ in exactly one bit. Write the function `fromGray`, which undoes that: given a code `g`, it returns the `n` whose code is `g`. Bit `i` of `n` is the exclusive or of bits `i` through 63 of `g`.

```c
long fromGray(long g);
```

`g` arrives in `x0`. `g` is any 64-bit value, passed as a `long`; treat it as unsigned. Return the result in `x0`.

## Examples

```
fromGray(0)  returns 0
fromGray(1)  returns 1
fromGray(3)  returns 2
fromGray(2)  returns 3
fromGray(6)  returns 4
```
