// int isLeapYear(long year)
        .section .text
        .global isLeapYear
isLeapYear:
        mov     x1, 400
        udiv    x2, x0, x1
        msub    x2, x2, x1, x0  // year % 400
        cbz     x2, leapYes
        mov     x1, 100
        udiv    x2, x0, x1
        msub    x2, x2, x1, x0  // year % 100
        cbz     x2, leapNo
        tst     x0, 3           // year % 4 == 0?
        b.ne    leapNo
leapYes:
        mov     w0, 1
        ret
leapNo:
        mov     w0, 0
        ret
