// long countPrimes(long n)
        .section .text
        .global countPrimes
// countIsPrime(k): 1 if k >= 2 is prime, else 0. A leaf: it calls nothing.
countIsPrime:
        mov     x1, 2           // d
countPrimeLoop:
        mul     x2, x1, x1
        cmp     x2, x0
        b.gt    countPrimeYes
        udiv    x3, x0, x1
        msub    x3, x3, x1, x0
        cbz     x3, countPrimeNo
        add     x1, x1, 1
        b       countPrimeLoop
countPrimeYes:
        mov     x0, 1
        ret
countPrimeNo:
        mov     x0, 0
        ret

        .equ    COUNT_STACK_BYTECOUNT, 48
countPrimes:
        stp     x29, x30, [sp, -COUNT_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        str     x21, [sp, 32]
        mov     x19, x0         // n
        mov     x20, 2          // k
        mov     x21, 0          // primes found
countNext:
        cmp     x20, x19
        b.gt    countDone
        mov     x0, x20
        bl      countIsPrime
        add     x21, x21, x0
        add     x20, x20, 1
        b       countNext
countDone:
        mov     x0, x21
        ldr     x21, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], COUNT_STACK_BYTECOUNT
        ret
