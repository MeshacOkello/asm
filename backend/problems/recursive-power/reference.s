// long powerRecursive(long base, long exp)
        .section .text
        .global powerRecursive
        .equ    POWER_STACK_BYTECOUNT, 32
powerRecursive:
        cbnz    x1, powerRecurse
        mov     x0, 1           // base^0
        ret
powerRecurse:
        stp     x29, x30, [sp, -POWER_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x0, x1, [sp, 16]        // keep base and exp for after the call
        lsr     x1, x1, 1
        bl      powerRecursive          // h = base^(exp / 2)
        mul     x0, x0, x0              // h * h
        ldp     x1, x2, [sp, 16]
        tbz     x2, 0, powerEven
        mul     x0, x0, x1              // odd exp: one more factor of base
powerEven:
        ldp     x29, x30, [sp], POWER_STACK_BYTECOUNT
        ret
