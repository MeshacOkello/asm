// long countDigits(long n)
        .section .text
        .global countDigits
countDigits:
        mov     x1, 0           // digits counted
        mov     x2, 10
digitLoop:
        sdiv    x0, x0, x2      // drop the last digit (works for negatives too)
        add     x1, x1, 1
        cbnz    x0, digitLoop   // a do-while loop, so 0 counts one digit
        mov     x0, x1
        ret
