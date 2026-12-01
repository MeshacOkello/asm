// int endsWith(const char *s, const char *suffix)
        .section .text
        .global endsWith
endsWith:
        mov     x2, x0          // find the end of s
endsLengthS:
        ldrb    w4, [x2], 1
        cbnz    w4, endsLengthS
        sub     x2, x2, x0
        sub     x2, x2, 1       // strlen(s)
        mov     x3, x1          // find the end of suffix
endsLengthSuffix:
        ldrb    w4, [x3], 1
        cbnz    w4, endsLengthSuffix
        sub     x3, x3, x1
        sub     x3, x3, 1       // strlen(suffix)
        cmp     x3, x2
        b.gt    endsNo          // longer than s
        add     x0, x0, x2
        sub     x0, x0, x3      // where suffix would start in s
endsCompare:
        ldrb    w4, [x1], 1
        cbz     w4, endsYes     // all of suffix matched
        ldrb    w5, [x0], 1
        cmp     w4, w5
        b.eq    endsCompare
endsNo:
        mov     w0, 0
        ret
endsYes:
        mov     w0, 1
        ret
