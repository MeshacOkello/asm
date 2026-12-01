// int isPrime(long n)
        .section .text
        .global isPrime
isPrime:
        cmp     x0, 2
        b.lt    primeNo         // 0 and 1 are not prime
        b.eq    primeYes        // 2 is
        tst     x0, 1
        b.eq    primeNo         // other even numbers are not
        mov     x1, 3           // odd divisors from 3
primeLoop:
        mul     x2, x1, x1
        cmp     x2, x0
        b.gt    primeYes        // no divisor up to sqrt(n)
        udiv    x3, x0, x1
        msub    x3, x3, x1, x0  // n % d
        cbz     x3, primeNo
        add     x1, x1, 2
        b       primeLoop
primeYes:
        mov     w0, 1
        ret
primeNo:
        mov     w0, 0
        ret
