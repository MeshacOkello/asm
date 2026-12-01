// long dedupeSorted(long *arr, long n)
        .section .text
        .global dedupeSorted
dedupeSorted:
        cbz     x1, dedupeEmpty
        mov     x3, 1           // write index: arr[0] is always kept
        mov     x4, 1           // read index
        ldr     x5, [x0]        // the last value kept
dedupeLoop:
        cmp     x4, x1
        b.ge    dedupeDone
        ldr     x6, [x0, x4, lsl 3]
        cmp     x6, x5
        b.eq    dedupeSkip      // a repeat
        str     x6, [x0, x3, lsl 3]
        add     x3, x3, 1
        mov     x5, x6
dedupeSkip:
        add     x4, x4, 1
        b       dedupeLoop
dedupeDone:
        mov     x0, x3
        ret
dedupeEmpty:
        mov     x0, 0
        ret
