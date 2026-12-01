// int compareLongs(long a, long b)
        .section .text
        .global compareLongs
compareLongs:
        cmp     x0, x1
        cset    w0, gt          // 1 when a > b, else 0
        csinv   w0, w0, wzr, ge // a < b: ~0 = -1
        ret
