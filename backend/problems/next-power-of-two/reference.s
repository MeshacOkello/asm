// long nextPowerOfTwo(long n)
        .section .text
        .global nextPowerOfTwo
nextPowerOfTwo:
        sub     x0, x0, 1       // n - 1, so a power of two maps to itself
        clz     x1, x0          // leading zeros of n - 1 (64 when n == 1)
        mov     x2, 64
        sub     x1, x2, x1      // bits needed for n - 1
        mov     x0, 1
        lsl     x0, x0, x1      // 2^bits
        ret
