// long lcm(long a, long b)
        .section .text
        .global lcm
// lcmGcd(a, b): gcd(a, b), by Euclid's algorithm. A leaf: it calls nothing.
lcmGcd:
        cbz     x1, lcmGcdDone
        udiv    x2, x0, x1
        msub    x2, x2, x1, x0
        mov     x0, x1
        mov     x1, x2
        b       lcmGcd
lcmGcdDone:
        ret

        .equ    LCM_STACK_BYTECOUNT, 32
lcm:
        stp     x29, x30, [sp, -LCM_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x0, x1, [sp, 16]        // a and b, needed after the call
        bl      lcmGcd
        ldp     x1, x2, [sp, 16]
        udiv    x1, x1, x0              // a / gcd
        mul     x0, x1, x2              // * b
        ldp     x29, x30, [sp], LCM_STACK_BYTECOUNT
        ret
