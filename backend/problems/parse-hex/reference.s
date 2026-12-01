// long parseHex(const char *s)
        .section .text
        .global parseHex
parseHex:
        mov     x1, 0           // value
hexLoop:
        ldrb    w2, [x0], 1
        cbz     w2, hexDone
        cmp     w2, 57          // '9'
        b.le    hexDigit
        orr     w2, w2, 32      // fold A-F to a-f
        sub     w2, w2, 87      // 'a' - 10
        b       hexAdd
hexDigit:
        sub     w2, w2, 48      // '0'
hexAdd:
        lsl     x1, x1, 4
        orr     x1, x1, x2
        b       hexLoop
hexDone:
        mov     x0, x1
        ret
