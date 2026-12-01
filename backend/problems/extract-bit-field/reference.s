// long extractBits(long x, long pos, long len)
        .section .text
        .global extractBits
extractBits:
        lsr     x0, x0, x1      // the field now starts at bit 0
        mov     x3, 64
        sub     x3, x3, x2      // 64 - len, between 0 and 63
        lsl     x0, x0, x3      // push the bits above the field out of the top
        lsr     x0, x0, x3      // and bring the field back down, zero-filled
        ret
