// long arraySum(const long *arr, long n)
        .section .text
        .global arraySum
arraySum:
        mov     x2, 0           // sum
sumLoop:
        cbz     x1, sumDone
        ldr     x3, [x0], 8     // x3 = *arr++
        add     x2, x2, x3
        sub     x1, x1, 1
        b       sumLoop
sumDone:
        mov     x0, x2
        ret
