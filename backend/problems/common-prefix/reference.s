// long commonPrefixLength(const char *a, const char *b)
        .section .text
        .global commonPrefixLength
commonPrefixLength:
        mov     x2, 0           // bytes matched
prefixLoop:
        ldrb    w3, [x0, x2]
        ldrb    w4, [x1, x2]
        cbz     w3, prefixDone  // a ended
        cmp     w3, w4          // differ, or b ended
        b.ne    prefixDone
        add     x2, x2, 1
        b       prefixLoop
prefixDone:
        mov     x0, x2
        ret
