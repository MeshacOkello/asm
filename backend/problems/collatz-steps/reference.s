// long collatzSteps(long n)
        .section .text
        .global collatzSteps
collatzSteps:
        mov     x1, 0           // steps
collatzLoop:
        cmp     x0, 1
        b.eq    collatzDone
        tst     x0, 1
        b.ne    collatzOdd
        lsr     x0, x0, 1       // even: halve
        b       collatzNext
collatzOdd:
        add     x0, x0, x0, lsl 1  // 3m
        add     x0, x0, 1          // 3m + 1
collatzNext:
        add     x1, x1, 1
        b       collatzLoop
collatzDone:
        mov     x0, x1
        ret
