// long signExtend(long x, long bits)
        .section .text
        .global signExtend
signExtend:
        mov     x2, 64
        sub     x2, x2, x1      // 64 - bits
        lsl     x0, x0, x2      // the field's sign bit becomes bit 63
        asr     x0, x0, x2      // the arithmetic shift copies it back down
        ret
