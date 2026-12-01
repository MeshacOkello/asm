// long dotProduct(const long *a, const long *b, long n)
        .section .text
        .global dotProduct
dotProduct:
        mov     x3, 0           // sum
dotLoop:
        cbz     x2, dotDone
        ldr     x4, [x0], 8     // *a++
        ldr     x5, [x1], 8     // *b++
        madd    x3, x4, x5, x3  // sum += a[i] * b[i]
        sub     x2, x2, 1
        b       dotLoop
dotDone:
        mov     x0, x3
        ret
