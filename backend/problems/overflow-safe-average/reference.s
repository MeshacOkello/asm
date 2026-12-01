// long average(long a, long b)
        .section .text
        .global average
average:
        and     x2, x0, x1          // bits a and b share: they add to 2 * (a & b)
        eor     x3, x0, x1          // bits only one has: they add to a ^ b
        add     x0, x2, x3, asr 1   // (a & b) + floor((a ^ b) / 2)
        ret
