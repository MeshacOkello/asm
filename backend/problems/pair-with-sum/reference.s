// int hasPairSum(const long *arr, long n, long target)
        .section .text
        .global hasPairSum
hasPairSum:
        mov     x3, 0           // i, from the left
        sub     x4, x1, 1       // j, from the right
pairLoop:
        cmp     x3, x4
        b.ge    pairNo          // the two ends met: no pair
        ldr     x5, [x0, x3, lsl 3]
        ldr     x6, [x0, x4, lsl 3]
        add     x7, x5, x6
        cmp     x7, x2
        b.eq    pairYes
        b.lt    pairLeft
        sub     x4, x4, 1       // too big: a smaller right element
        b       pairLoop
pairLeft:
        add     x3, x3, 1       // too small: a bigger left element
        b       pairLoop
pairYes:
        mov     w0, 1
        ret
pairNo:
        mov     w0, 0
        ret
