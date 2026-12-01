// long stringHash(const char *s)
        .section .text
        .global stringHash
stringHash:
        mov     x1, 0           // h
        mov     x2, 31
hashLoop:
        ldrb    w3, [x0], 1     // zero-extended into x3
        cbz     w3, hashDone
        madd    x1, x1, x2, x3  // h = h * 31 + c
        b       hashLoop
hashDone:
        mov     x0, x1
        ret
