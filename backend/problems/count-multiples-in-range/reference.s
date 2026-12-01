// long countMultiples(long lo, long hi, long k)
        .section .text
        .global countMultiples
countMultiples:
        sdiv    x3, x1, x2      // hi / k, truncated
        msub    x4, x3, x2, x1
        cmp     x4, 0
        cset    x4, lt
        sub     x3, x3, x4      // floor(hi / k): multiples of k up to hi, from 0
        sub     x0, x0, 1       // lo - 1
        sdiv    x5, x0, x2
        msub    x4, x5, x2, x0
        cmp     x4, 0
        cset    x4, lt
        sub     x5, x5, x4      // floor((lo - 1) / k)
        sub     x0, x3, x5
        ret
