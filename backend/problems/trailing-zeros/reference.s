// long trailingZeros(long x)
        .section .text
        .global trailingZeros
trailingZeros:
        rbit    x0, x0          // reverse the bits: trailing zeros become leading
        clz     x0, x0          // count leading zeros (64 for 0)
        ret
