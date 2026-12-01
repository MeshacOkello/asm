// long fromGray(long g)
        .section .text
        .global fromGray
fromGray:
        eor     x0, x0, x0, lsr 1   // after these six steps every bit is the
        eor     x0, x0, x0, lsr 2   // xor of itself and all the bits above it
        eor     x0, x0, x0, lsr 4
        eor     x0, x0, x0, lsr 8
        eor     x0, x0, x0, lsr 16
        eor     x0, x0, x0, lsr 32
        ret
