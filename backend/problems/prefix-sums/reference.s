// void prefixSums(long *arr, long n)
        .section .text
        .global prefixSums
prefixSums:
        mov     x2, 0           // running total
prefixLoop:
        cbz     x1, prefixDone
        ldr     x3, [x0]
        add     x2, x2, x3
        str     x2, [x0], 8
        sub     x1, x1, 1
        b       prefixLoop
prefixDone:
        ret
