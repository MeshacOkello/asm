// long quadratic(long a, long b, long c, long x)
        .section .text
        .global quadratic
quadratic:
        madd    x0, x0, x3, x1  // a*x + b
        madd    x0, x0, x3, x2  // (a*x + b)*x + c
        ret
