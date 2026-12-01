// long insertBits(long x, long field, long pos, long len)
        .section .text
        .global insertBits
insertBits:
        mov     x4, 64
        sub     x4, x4, x3      // 64 - len
        mov     x5, -1
        lsr     x5, x5, x4      // len one bits
        and     x1, x1, x5      // keep only field's low len bits
        lsl     x5, x5, x2      // the mask, in place
        lsl     x1, x1, x2      // the field, in place
        bic     x0, x0, x5      // clear the old field
        orr     x0, x0, x1      // and put in the new one
        ret
