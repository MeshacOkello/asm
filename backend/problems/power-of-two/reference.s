// int isPowerOfTwo(long x)
        .section .text
        .global isPowerOfTwo
isPowerOfTwo:
        cmp     x0, 0
        b.le    powerNo         // zero and negatives are not
        sub     x1, x0, 1
        tst     x0, x1          // a power of two shares no bits with x - 1
        cset    w0, eq
        ret
powerNo:
        mov     w0, 0
        ret
