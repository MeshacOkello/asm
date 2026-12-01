// long countValue(const long *arr, long n, long value)
        .section .text
        .global countValue
countValue:
        mov     x3, 0           // count
countLoop:
        cbz     x1, countDone
        ldr     x4, [x0], 8
        cmp     x4, x2
        cinc    x3, x3, eq      // count += (element == value)
        sub     x1, x1, 1
        b       countLoop
countDone:
        mov     x0, x3
        ret
