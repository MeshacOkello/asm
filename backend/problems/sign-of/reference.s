// long signOf(long n)
        .section .text
        .global signOf
signOf:
        cmp     x0, 0
        cset    x1, gt          // 1 when n > 0, else 0
        csinv   x0, x1, xzr, ge // n < 0: ~0 = -1
        ret
