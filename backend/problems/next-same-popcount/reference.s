// long nextSamePopcount(long x)
        .section .text
        .global nextSamePopcount
nextSamePopcount:
        neg     x1, x0
        and     x1, x1, x0      // c = the lowest 1 bit of x
        add     x2, x0, x1      // r = x + c: the block's top bit moves up
        eor     x3, x2, x0      // the bits that changed: the block plus one
        lsr     x3, x3, 2
        udiv    x3, x3, x1      // shift them down to bit 0
        orr     x0, x3, x2
        ret
