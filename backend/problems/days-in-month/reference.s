// long daysInMonth(long month, long year)
        .section .text
        .global daysInMonth
daysInMonth:
        cmp     x0, 2
        b.eq    dimFebruary
        cmp     x0, 4
        b.eq    dimThirty
        cmp     x0, 6
        b.eq    dimThirty
        cmp     x0, 9
        b.eq    dimThirty
        cmp     x0, 11
        b.eq    dimThirty
        mov     x0, 31
        ret
dimThirty:
        mov     x0, 30
        ret
dimFebruary:
        mov     x0, 29
        mov     x2, 400
        udiv    x3, x1, x2
        msub    x3, x3, x2, x1  // year % 400
        cbz     x3, dimDone     // divisible by 400: leap
        mov     x2, 100
        udiv    x3, x1, x2
        msub    x3, x3, x2, x1  // year % 100
        cbz     x3, dimCommon   // a century, but not a 400th year
        tst     x1, 3
        b.eq    dimDone         // divisible by 4: leap
dimCommon:
        mov     x0, 28
dimDone:
        ret
