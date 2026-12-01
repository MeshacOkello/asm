// long findSubstring(const char *text, const char *pattern)
        .section .text
        .global findSubstring
findSubstring:
        mov     x2, x0          // keep the start of text
findOuter:
        mov     x3, x0          // where this attempt reads text
        mov     x4, x1          // and the pattern
findInner:
        ldrb    w5, [x4], 1
        cbz     w5, findFound   // the whole pattern matched
        ldrb    w6, [x3], 1
        cmp     w5, w6
        b.eq    findInner
        ldrb    w6, [x0], 1     // mismatch: start one byte later,
        cbnz    w6, findOuter   //   unless text has ended
        mov     x0, -1
        ret
findFound:
        sub     x0, x0, x2      // index of the start
        ret
