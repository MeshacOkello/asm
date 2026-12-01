// long mc91(long n)
        .section .text
        .global mc91
        .equ    MC91_STACK_BYTECOUNT, 16
mc91:
        cmp     x0, 100
        b.le    mc91Recurse
        sub     x0, x0, 10
        ret
mc91Recurse:
        stp     x29, x30, [sp, -MC91_STACK_BYTECOUNT]!
        mov     x29, sp
        add     x0, x0, 11
        bl      mc91                    // mc91(n + 11)
        bl      mc91                    // mc91(that)
        ldp     x29, x30, [sp], MC91_STACK_BYTECOUNT
        ret
