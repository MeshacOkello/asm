// long popCount(long x)
        .section .text
        .global popCount
popCount:
        mov     x1, 0           // count
popLoop:
        cbz     x0, popDone
        and     x2, x0, 1       // lowest bit
        add     x1, x1, x2
        lsr     x0, x0, 1       // logical shift: zeros come in from the top
        b       popLoop
popDone:
        mov     x0, x1
        ret
