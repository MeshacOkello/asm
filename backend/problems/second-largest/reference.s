// long secondLargest(const long *arr, long n)
        .section .text
        .global secondLargest
secondLargest:
        ldr     x2, [x0]        // largest so far
        mov     x3, 1
        lsl     x3, x3, 63      // second so far: LONG_MIN
        mov     x4, 1           // i
secondLoop:
        cmp     x4, x1
        b.ge    secondDone
        ldr     x5, [x0, x4, lsl 3]
        cmp     x5, x2
        b.le    secondNotLarger
        mov     x3, x2          // a new largest: the old one is second
        mov     x2, x5
        b       secondNext
secondNotLarger:
        b.eq    secondNext      // equal to the largest: ignore it
        cmp     x5, x3
        csel    x3, x5, x3, gt
secondNext:
        add     x4, x4, 1
        b       secondLoop
secondDone:
        mov     x0, x3
        ret
