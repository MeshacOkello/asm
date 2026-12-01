// long digitSum(long n)
        .section .text
        .global digitSum
digitSum:
        mov     x1, 0           // sum
        mov     x2, 10
sumLoop:
        cbz     x0, sumDone
        udiv    x3, x0, x2      // n / 10
        msub    x4, x3, x2, x0  // n % 10, the last digit
        add     x1, x1, x4
        mov     x0, x3
        b       sumLoop
sumDone:
        mov     x0, x1
        ret
