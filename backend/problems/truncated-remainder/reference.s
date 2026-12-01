// long remainderOf(long a, long b)
        .section .text
        .global remainderOf
remainderOf:
        sdiv    x2, x0, x1      // q = a / b, truncated toward zero
        msub    x0, x2, x1, x0  // a - q * b
        ret
