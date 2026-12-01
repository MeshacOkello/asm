// long arrayGcd(const long *arr, long n)
        .section .text
        .global arrayGcd
// pairGcd(a, b): gcd of two non-negative numbers. A leaf: it calls nothing.
pairGcd:
        cbz     x1, pairGcdDone
        udiv    x2, x0, x1
        msub    x2, x2, x1, x0
        mov     x0, x1
        mov     x1, x2
        b       pairGcd
pairGcdDone:
        ret

        .equ    FOLD_STACK_BYTECOUNT, 48
arrayGcd:
        stp     x29, x30, [sp, -FOLD_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        str     x21, [sp, 32]
        mov     x19, x0         // next element
        mov     x20, x1         // elements left
        mov     x21, 0          // g
foldLoop:
        cbz     x20, foldDone
        ldr     x1, [x19], 8
        cmp     x1, 0
        cneg    x1, x1, lt      // |arr[i]|
        mov     x0, x21
        bl      pairGcd
        mov     x21, x0
        sub     x20, x20, 1
        b       foldLoop
foldDone:
        mov     x0, x21
        ldr     x21, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], FOLD_STACK_BYTECOUNT
        ret
