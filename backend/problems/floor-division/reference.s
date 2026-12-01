// long floorDiv(long a, long b)
        .section .text
        .global floorDiv
floorDiv:
        sdiv    x2, x0, x1      // q = a / b, truncated toward zero
        msub    x3, x2, x1, x0  // r = a - q * b
        cbz     x3, floorDone   // exact: truncating is flooring
        eor     x4, x3, x1      // r and b have opposite signs
        cmp     x4, 0           //   exactly when the true quotient is negative
        b.ge    floorDone
        sub     x2, x2, 1       // round down instead of toward zero
floorDone:
        mov     x0, x2
        ret
