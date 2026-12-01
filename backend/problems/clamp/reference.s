// long clamp(long x, long lo, long hi)
        .section .text
        .global clamp
clamp:
        cmp     x0, x1
        csel    x0, x1, x0, lt  // below lo: lo
        cmp     x0, x2
        csel    x0, x2, x0, gt  // above hi: hi
        ret
