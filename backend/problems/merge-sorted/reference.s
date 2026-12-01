// void mergeSorted(const long *a, long na, const long *b, long nb, long *out)
        .section .text
        .global mergeSorted
mergeSorted:
mergeLoop:
        cbz     x1, mergeRestB          // a is used up
        cbz     x3, mergeRestA          // b is used up
        ldr     x5, [x0]
        ldr     x6, [x2]
        cmp     x5, x6
        b.gt    mergeTakeB
        str     x5, [x4], 8             // a's element is smaller or equal
        add     x0, x0, 8
        sub     x1, x1, 1
        b       mergeLoop
mergeTakeB:
        str     x6, [x4], 8
        add     x2, x2, 8
        sub     x3, x3, 1
        b       mergeLoop
mergeRestA:
        cbz     x1, mergeDone
        ldr     x5, [x0], 8
        str     x5, [x4], 8
        sub     x1, x1, 1
        b       mergeRestA
mergeRestB:
        cbz     x3, mergeDone
        ldr     x6, [x2], 8
        str     x6, [x4], 8
        sub     x3, x3, 1
        b       mergeRestB
mergeDone:
        ret
