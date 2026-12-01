// void floodFill(long *grid, long rows, long cols, long row, long col, long color)
        .section .text
        .global floodFill
        .equ    FILL_STACK_BYTECOUNT, 64
floodFill:
        madd    x6, x3, x2, x4          // row * cols + col
        ldr     x7, [x0, x6, lsl 3]     // the original value
        cmp     x7, x5
        b.eq    fillReturn              // already that color: nothing to do
        stp     x29, x30, [sp, -FILL_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        stp     x21, x22, [sp, 32]
        str     x23, [sp, 48]
        mov     x19, x0                 // grid    } the same for every
        mov     x20, x1                 // rows    } call of fillFrom, which
        mov     x21, x2                 // cols    } never changes x19-x23
        mov     x22, x7                 // original value
        mov     x23, x5                 // color
        mov     x0, x3
        mov     x1, x4
        bl      fillFrom
        ldr     x23, [sp, 48]
        ldp     x21, x22, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], FILL_STACK_BYTECOUNT
fillReturn:
        ret

// fillFrom(r, c): fill from cell (r, c) if it is inside and holds the original value.
        .equ    FROM_STACK_BYTECOUNT, 32
fillFrom:
        cmp     x0, x20
        b.hs    fillSkip                // r < 0 or r >= rows (unsigned compare)
        cmp     x1, x21
        b.hs    fillSkip                // c < 0 or c >= cols
        madd    x2, x0, x21, x1
        ldr     x3, [x19, x2, lsl 3]
        cmp     x3, x22
        b.ne    fillSkip
        str     x23, [x19, x2, lsl 3]   // paint it
        stp     x29, x30, [sp, -FROM_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x0, x1, [sp, 16]
        sub     x0, x0, 1
        bl      fillFrom                // up
        ldp     x0, x1, [sp, 16]
        add     x0, x0, 1
        bl      fillFrom                // down
        ldp     x0, x1, [sp, 16]
        sub     x1, x1, 1
        bl      fillFrom                // left
        ldp     x0, x1, [sp, 16]
        add     x1, x1, 1
        bl      fillFrom                // right
        ldp     x29, x30, [sp], FROM_STACK_BYTECOUNT
fillSkip:
        ret
