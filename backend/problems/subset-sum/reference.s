// int subsetSum(const long *arr, long n, long target)
        .section .text
        .global subsetSum
        .equ    SUBSET_STACK_BYTECOUNT, 48
subsetSum:
        cbnz    x1, subsetRecurse
        cmp     x2, 0
        cset    w0, eq                  // no elements: only 0 can be made
        ret
subsetRecurse:
        stp     x29, x30, [sp, -SUBSET_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        str     x21, [sp, 32]
        mov     x19, x0                 // arr
        mov     x20, x1                 // n
        mov     x21, x2                 // target
        ldr     x3, [x19]
        add     x0, x19, 8
        sub     x1, x20, 1
        sub     x2, x21, x3
        bl      subsetSum               // use arr[0]
        cbnz    w0, subsetDone
        add     x0, x19, 8
        sub     x1, x20, 1
        mov     x2, x21
        bl      subsetSum               // skip arr[0]
subsetDone:
        ldr     x21, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], SUBSET_STACK_BYTECOUNT
        ret
