// long gcd(long a, long b)
        .section .text
        .global gcd
gcd:
gcdLoop:
        cbz     x1, gcdDone
        udiv    x2, x0, x1
        msub    x2, x2, x1, x0  // a % b
        mov     x0, x1          // a = b
        mov     x1, x2          // b = a % b
        b       gcdLoop
gcdDone:
        ret
