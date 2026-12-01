// long fibFrom(long a, long b, long n)
        .section .text
        .global fibFrom
        .equ    FIB_STACK_BYTECOUNT, 48
fibFrom:
        cmp     x2, 1
        b.gt    fibRecurse
        csel    x0, x0, x1, lt          // n == 0: a, n == 1: b
        ret
fibRecurse:
        stp     x29, x30, [sp, -FIB_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        stp     x21, x22, [sp, 32]
        mov     x19, x0                 // a
        mov     x20, x1                 // b
        mov     x21, x2                 // n
        sub     x2, x21, 1
        bl      fibFrom                 // f(n - 1)
        mov     x22, x0
        mov     x0, x19
        mov     x1, x20
        sub     x2, x21, 2
        bl      fibFrom                 // f(n - 2)
        add     x0, x0, x22
        ldp     x21, x22, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], FIB_STACK_BYTECOUNT
        ret
