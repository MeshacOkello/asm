// long maxDigitSumIndex(const long *arr, long n)
        .section .text
        .global maxDigitSumIndex
// digitTotal(v): the sum of the decimal digits of v, read as unsigned.
digitTotal:
        mov     x1, 0
        mov     x2, 10
digitTotalLoop:
        cbz     x0, digitTotalDone
        udiv    x3, x0, x2
        msub    x4, x3, x2, x0
        add     x1, x1, x4
        mov     x0, x3
        b       digitTotalLoop
digitTotalDone:
        mov     x0, x1
        ret

        .equ    BEST_STACK_BYTECOUNT, 64
maxDigitSumIndex:
        stp     x29, x30, [sp, -BEST_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        stp     x21, x22, [sp, 32]
        str     x23, [sp, 48]
        mov     x19, x0         // arr
        mov     x20, x1         // n
        mov     x21, 0          // i
        mov     x22, -1         // best digit sum so far
        mov     x23, 0          // its index
bestNext:
        cmp     x21, x20
        b.ge    bestDone
        ldr     x0, [x19, x21, lsl 3]
        cmp     x0, 0
        cneg    x0, x0, lt      // |v|; LONG_MIN stays 2^63 as unsigned
        bl      digitTotal
        cmp     x0, x22
        b.le    bestSkip        // only a strictly larger sum wins
        mov     x22, x0
        mov     x23, x21
bestSkip:
        add     x21, x21, 1
        b       bestNext
bestDone:
        mov     x0, x23
        ldr     x23, [sp, 48]
        ldp     x21, x22, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], BEST_STACK_BYTECOUNT
        ret
