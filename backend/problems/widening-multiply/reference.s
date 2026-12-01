// long widenMultiply(int a, int b)
        .section .text
        .global widenMultiply
widenMultiply:
        smull   x0, w0, w1      // signed 32 x 32 -> 64-bit product
        ret
