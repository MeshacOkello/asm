// long evaluatePolynomial(const long *coeffs, long n, long x)
        .section .text
        .global evaluatePolynomial
evaluatePolynomial:
        mov     x3, 0           // value
hornerLoop:
        cbz     x1, hornerDone
        sub     x1, x1, 1       // from the highest coefficient down
        ldr     x4, [x0, x1, lsl 3]
        madd    x3, x3, x2, x4  // value = value * x + coeffs[i]
        b       hornerLoop
hornerDone:
        mov     x0, x3
        ret
