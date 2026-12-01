// long incrementDigits(long *digits, long n)
        .section .text
        .global incrementDigits
incrementDigits:
        sub     x1, x1, 1               // i = n - 1, the least significant digit
incrementLoop:
        cmp     x1, 0
        b.lt    incrementCarry          // carried out of the top digit
        ldr     x2, [x0, x1, lsl 3]
        cmp     x2, 9
        b.ne    incrementBump
        str     xzr, [x0, x1, lsl 3]    // 9 + 1: write 0 and carry
        sub     x1, x1, 1
        b       incrementLoop
incrementBump:
        add     x2, x2, 1
        str     x2, [x0, x1, lsl 3]
        mov     x0, 0
        ret
incrementCarry:
        mov     x0, 1
        ret
