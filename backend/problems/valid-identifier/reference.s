// int isIdentifier(const char *s)
        .section .text
        .global isIdentifier
isIdentifier:
        ldrb    w1, [x0], 1
        cbz     w1, identifierNo        // empty
        cmp     w1, 95                  // '_'
        b.eq    identifierRest
        orr     w2, w1, 32              // fold upper case to lower case
        sub     w2, w2, 97
        cmp     w2, 25
        b.hi    identifierNo            // not a letter
identifierRest:
        ldrb    w1, [x0], 1
        cbz     w1, identifierYes
        cmp     w1, 95
        b.eq    identifierRest
        sub     w2, w1, 48
        cmp     w2, 9
        b.ls    identifierRest          // a digit
        orr     w2, w1, 32
        sub     w2, w2, 97
        cmp     w2, 25
        b.ls    identifierRest          // a letter
identifierNo:
        mov     w0, 0
        ret
identifierYes:
        mov     w0, 1
        ret
