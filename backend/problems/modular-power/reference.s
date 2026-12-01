// long modPow(long base, long exp, long mod)
        .section .text
        .global modPow
modPow:
        udiv    x3, x0, x2
        msub    x0, x3, x2, x0  // base %= mod
        mov     x3, 1
        udiv    x4, x3, x2
        msub    x3, x4, x2, x3  // result = 1 % mod
powerLoop:
        cbz     x1, powerDone
        tbz     x1, 0, powerSquare
        mul     x3, x3, x0      // odd exponent: result *= base
        udiv    x4, x3, x2
        msub    x3, x4, x2, x3
powerSquare:
        mul     x0, x0, x0      // base = base^2 % mod
        udiv    x4, x0, x2
        msub    x0, x4, x2, x0
        lsr     x1, x1, 1
        b       powerLoop
powerDone:
        mov     x0, x3
        ret
