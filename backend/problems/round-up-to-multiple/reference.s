// long roundUp(long n, long m)
        .section .text
        .global roundUp
roundUp:
        add     x2, x0, x1      // n + m - 1 ...
        sub     x2, x2, 1
        udiv    x2, x2, x1      // ... divided by m is the number of multiples
        mul     x0, x2, x1
        ret
