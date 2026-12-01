John McCarthy's 91 function is defined by a recursion that calls itself on its own result:

```c
long mc91(long n) {
    if (n > 100)
        return n - 10;
    return mc91(mc91(n + 11));
}
```

Write it in assembly, recursion and all.

```c
long mc91(long n);
```

`n` arrives in `x0`. `n` is between -50 and 10⁶. Return the result in `x0`.

## Examples

```
mc91(150)  returns 140
mc91(101)  returns 91
mc91(100)  returns 91
mc91(99)   returns 91
mc91(0)    returns 91
```
