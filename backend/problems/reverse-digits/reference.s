// long reverseDigits(long n)
        .section .text
        .global reverseDigits
reverseDigits:
        mov     x1, 0           // reversed so far
        mov     x2, 10
reverseLoop:
        cbz     x0, reverseDone
        udiv    x3, x0, x2      // n / 10
        msub    x4, x3, x2, x0  // last digit
        madd    x1, x1, x2, x4  // reversed = reversed * 10 + digit
        mov     x0, x3
        b       reverseLoop
reverseDone:
        mov     x0, x1
        ret
