// long choose(long n, long k)
        .section .text
        .global choose
choose:
        sub     x2, x0, x1      // n - k
        cmp     x1, x2
        csel    x1, x2, x1, gt  // k = min(k, n - k)
        sub     x2, x0, x1      // n - k for the new k
        mov     x3, 1           // c = C(n - k, 0)
        mov     x4, 1           // i
chooseLoop:
        cmp     x4, x1
        b.gt    chooseDone
        add     x5, x2, x4      // n - k + i
        mul     x3, x3, x5
        udiv    x3, x3, x4      // c = c * (n - k + i) / i, exactly
        add     x4, x4, 1
        b       chooseLoop
chooseDone:
        mov     x0, x3
        ret
