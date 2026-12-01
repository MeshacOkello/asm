// void moveZerosToEnd(long *arr, long n)
        .section .text
        .global moveZerosToEnd
moveZerosToEnd:
        mov     x2, 0           // write index
        mov     x3, 0           // read index
zerosCompact:
        cmp     x3, x1
        b.ge    zerosFill
        ldr     x4, [x0, x3, lsl 3]
        cbz     x4, zerosSkip
        str     x4, [x0, x2, lsl 3]     // keep the nonzero elements, in order
        add     x2, x2, 1
zerosSkip:
        add     x3, x3, 1
        b       zerosCompact
zerosFill:
        cmp     x2, x1
        b.ge    zerosDone
        str     xzr, [x0, x2, lsl 3]    // then zeros up to n
        add     x2, x2, 1
        b       zerosFill
zerosDone:
        ret
