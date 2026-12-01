// int compareStrings(const char *a, const char *b)
        .section .text
        .global compareStrings
compareStrings:
compareLoop:
        ldrb    w2, [x0], 1
        ldrb    w3, [x1], 1
        cmp     w2, w3
        b.ne    compareDiffer   // includes one string ending first
        cbnz    w2, compareLoop // equal so far, and not the end
        mov     w0, 0
        ret
compareDiffer:
        mov     w0, 1
        mov     w4, -1
        csel    w0, w4, w0, lo  // unsigned lower: -1
        ret
