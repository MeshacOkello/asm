// long modInverse(long a, long m)
        .section .text
        .global modInverse
// extendedGcd(a, b): x in x0 and y in x1 with a*x + b*y = gcd(a, b)
        .equ    EGCD_STACK_BYTECOUNT, 32
extendedGcd:
        cbnz    x1, egcdRecurse
        mov     x0, 1
        mov     x1, 0
        ret
egcdRecurse:
        stp     x29, x30, [sp, -EGCD_STACK_BYTECOUNT]!
        mov     x29, sp
        sdiv    x2, x0, x1              // q = a / b
        str     x2, [sp, 16]
        msub    x3, x2, x1, x0          // a % b
        mov     x0, x1
        mov     x1, x3
        bl      extendedGcd             // x', y' for (b, a % b)
        ldr     x2, [sp, 16]
        msub    x3, x2, x1, x0          // x' - q * y'
        mov     x0, x1                  // x = y'
        mov     x1, x3                  // y = x' - q * y'
        ldp     x29, x30, [sp], EGCD_STACK_BYTECOUNT
        ret

        .equ    INVERSE_STACK_BYTECOUNT, 32
modInverse:
        stp     x29, x30, [sp, -INVERSE_STACK_BYTECOUNT]!
        mov     x29, sp
        str     x1, [sp, 16]            // keep m
        bl      extendedGcd
        ldr     x1, [sp, 16]
        sdiv    x2, x0, x1
        msub    x0, x2, x1, x0          // x % m, with the sign of x
        cmp     x0, 0
        b.ge    inverseDone
        add     x0, x0, x1              // into 0 .. m - 1
inverseDone:
        ldp     x29, x30, [sp], INVERSE_STACK_BYTECOUNT
        ret
