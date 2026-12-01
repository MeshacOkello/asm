// long parseInteger(const char *s)
        .section .text
        .global parseInteger
parseInteger:
        mov     x1, 0           // value
        mov     x2, 0           // 1 if negative
        mov     x4, 10
        ldrb    w3, [x0]
        cmp     w3, 45          // '-'
        b.ne    parsePlus
        mov     x2, 1
        add     x0, x0, 1
        b       parseLoop
parsePlus:
        cmp     w3, 43          // '+'
        b.ne    parseLoop
        add     x0, x0, 1
parseLoop:
        ldrb    w3, [x0], 1
        cbz     w3, parseDone
        sub     x3, x3, 48      // digit value
        madd    x1, x1, x4, x3  // value = value * 10 + digit
        b       parseLoop
parseDone:
        cbz     x2, parseReturn
        neg     x1, x1          // wraps correctly for LONG_MIN too
parseReturn:
        mov     x0, x1
        ret
