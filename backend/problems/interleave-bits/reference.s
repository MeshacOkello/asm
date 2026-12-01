// long interleaveBits(long x, long y)
        .section .text
        .global interleaveBits
interleaveBits:
        mov     x2, 0           // result
        mov     x3, 0           // i
interleaveLoop:
        lsr     x4, x0, x3
        and     x4, x4, 1       // bit i of x
        lsl     x5, x3, 1       // 2i
        lsl     x4, x4, x5
        orr     x2, x2, x4
        lsr     x4, x1, x3
        and     x4, x4, 1       // bit i of y
        add     x5, x5, 1       // 2i + 1
        lsl     x4, x4, x5
        orr     x2, x2, x4
        add     x3, x3, 1
        cmp     x3, 32
        b.lt    interleaveLoop
        mov     x0, x2
        ret
