// long countPalindromes(long lo, long hi)
        .section .text
        .global countPalindromes
// isPalindromeNumber(k): 1 if k reads the same reversed, else 0.
isPalindromeNumber:
        mov     x1, x0          // what is left of k
        mov     x2, 0           // k reversed
        mov     x3, 10
palindromeDigits:
        cbz     x1, palindromeCompare
        udiv    x4, x1, x3
        msub    x5, x4, x3, x1
        madd    x2, x2, x3, x5
        mov     x1, x4
        b       palindromeDigits
palindromeCompare:
        cmp     x0, x2
        cset    x0, eq
        ret

        .equ    RANGE_STACK_BYTECOUNT, 48
countPalindromes:
        stp     x29, x30, [sp, -RANGE_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        str     x21, [sp, 32]
        mov     x19, x0         // k
        mov     x20, x1         // hi
        mov     x21, 0          // count
rangeLoop:
        cmp     x19, x20
        b.gt    rangeDone
        mov     x0, x19
        bl      isPalindromeNumber
        add     x21, x21, x0
        add     x19, x19, 1
        b       rangeLoop
rangeDone:
        mov     x0, x21
        ldr     x21, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], RANGE_STACK_BYTECOUNT
        ret
