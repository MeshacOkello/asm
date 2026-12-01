// void scaleArray(long *arr, long n, long factor)
        .section .text
        .global scaleArray
scaleArray:
        cbz     x1, scaleDone
        ldr     x3, [x0]
        mul     x3, x3, x2
        str     x3, [x0], 8     // *arr++ *= factor
        sub     x1, x1, 1
        b       scaleArray
scaleDone:
        ret
