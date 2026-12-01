// long median3(long a, long b, long c)
        .section .text
        .global median3
median3:
        cmp     x0, x1
        csel    x3, x0, x1, lt  // lo = min(a, b)
        csel    x4, x1, x0, lt  // hi = max(a, b)
        cmp     x4, x2
        csel    x4, x4, x2, lt  // min(hi, c)
        cmp     x3, x4
        csel    x0, x3, x4, gt  // max(lo, min(hi, c))
        ret
