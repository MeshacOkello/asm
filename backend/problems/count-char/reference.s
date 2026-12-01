// long countChar(const char *s, long c)
        .section .text
        .global countChar
countChar:
        mov     x2, 0           // count
countCharLoop:
        ldrb    w3, [x0], 1     // unsigned byte, then s++
        cbz     w3, countCharDone
        cmp     x3, x1
        cinc    x2, x2, eq
        b       countCharLoop
countCharDone:
        mov     x0, x2
        ret
