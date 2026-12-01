// int unsignedLess(long a, long b)
        .section .text
        .global unsignedLess
unsignedLess:
        cmp     x0, x1
        cset    w0, lo          // lo: unsigned lower
        ret
