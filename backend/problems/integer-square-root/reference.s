// long isqrt(long n)
        .section .text
        .global isqrt
isqrt:
        mov     x1, 0           // root so far
        mov     x2, 1
        lsl     x2, x2, 29      // bit: 2^29 is the highest bit a root can have
sqrtLoop:
        add     x3, x1, x2      // try setting this bit
        mul     x4, x3, x3
        cmp     x4, x0
        csel    x1, x3, x1, ls  // keep it when (root + bit)^2 <= n
        lsr     x2, x2, 1
        cbnz    x2, sqrtLoop
        mov     x0, x1
        ret
