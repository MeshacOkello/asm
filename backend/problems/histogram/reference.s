// void histogram(const long *data, long n, long *counts, long k)
        .section .text
        .global histogram
histogram:
        mov     x4, 0
histogramClear:
        cmp     x4, x3
        b.ge    histogramCount
        str     xzr, [x2, x4, lsl 3]    // counts[i] = 0
        add     x4, x4, 1
        b       histogramClear
histogramCount:
        cbz     x1, histogramDone
        ldr     x5, [x0], 8             // v = *data++
        ldr     x6, [x2, x5, lsl 3]
        add     x6, x6, 1
        str     x6, [x2, x5, lsl 3]     // counts[v]++
        sub     x1, x1, 1
        b       histogramCount
histogramDone:
        ret
