Write the function `stringHash`, which computes the polynomial hash Java uses for strings, over the bytes of `s`: start with h = 0, and for each byte `c`, in order, set h = h × 31 + c. The arithmetic wraps around as `mul` and `add` do, keeping only the low 64 bits.

```c
long stringHash(const char *s);
```

`s` arrives in `x0`. Read each byte as **unsigned** (0 to 255). `s` holds at most 1000 bytes. Return the result in `x0`.

## Examples

```
stringHash("")          returns 0
stringHash("a")         returns 97
stringHash("ab")        returns 3105
stringHash("hello")     returns 99162322
stringHash("\xc3\xa9")  returns 6214
```
