// void rotateRight(long *arr, long n, long k)
        .section .text
        .global rotateRight
// reverseRange(first, last): reverse the elements from *first to *last.
reverseRange:
        cmp     x0, x1
        b.hs    reverseRangeDone
        ldr     x2, [x0]
        ldr     x3, [x1]
        str     x3, [x0], 8
        str     x2, [x1], -8
        b       reverseRange
reverseRangeDone:
        ret

        .equ    ROTATE_STACK_BYTECOUNT, 48
rotateRight:
        cbz     x1, rotateReturn        // no elements
        udiv    x3, x2, x1
        msub    x2, x3, x1, x2          // k %= n
        cbz     x2, rotateReturn        // a whole number of turns
        stp     x29, x30, [sp, -ROTATE_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        str     x21, [sp, 32]
        mov     x19, x0                 // arr
        mov     x20, x1                 // n
        mov     x21, x2                 // k
        add     x1, x19, x20, lsl 3
        sub     x1, x1, 8
        bl      reverseRange            // reverse arr[0 .. n-1]
        mov     x0, x19
        add     x1, x19, x21, lsl 3
        sub     x1, x1, 8
        bl      reverseRange            // reverse arr[0 .. k-1]
        add     x0, x19, x21, lsl 3
        add     x1, x19, x20, lsl 3
        sub     x1, x1, 8
        bl      reverseRange            // reverse arr[k .. n-1]
        ldr     x21, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], ROTATE_STACK_BYTECOUNT
rotateReturn:
        ret
