// long extractBits(long x, long pos, long len)
// x in x0, pos in x1, len in x2. Return bits pos .. pos+len-1 of x, zero-extended.
        .section .text
        .global extractBits
extractBits:
        // Your code here
        mov     x0, 0
        ret
