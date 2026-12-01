// void transpose(long *matrix, long n)
        .section .text
        .global transpose
transpose:
        mov     x2, 0                   // i
transposeRow:
        cmp     x2, x1
        b.ge    transposeDone
        add     x3, x2, 1               // j, from just right of the diagonal
transposeColumn:
        cmp     x3, x1
        b.ge    transposeNextRow
        madd    x4, x2, x1, x3          // i*n + j
        madd    x5, x3, x1, x2          // j*n + i
        ldr     x6, [x0, x4, lsl 3]
        ldr     x7, [x0, x5, lsl 3]
        str     x7, [x0, x4, lsl 3]
        str     x6, [x0, x5, lsl 3]
        add     x3, x3, 1
        b       transposeColumn
transposeNextRow:
        add     x2, x2, 1
        b       transposeRow
transposeDone:
        ret
