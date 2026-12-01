// long squareDiff(long a, long b)
        .section .text
        .global squareDiff
squareDiff:
        mul     x2, x0, x0      // a * a
        msub    x0, x1, x1, x2  // a*a - b*b
        ret
