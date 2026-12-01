// long rotateLeft(long x, long n)
        .section .text
        .global rotateLeft
rotateLeft:
        neg     x1, x1          // rotating left by n is rotating right by -n
        ror     x0, x0, x1      // the rotation amount is taken modulo 64
        ret
