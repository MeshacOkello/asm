// long clamp(long x, long lo, long hi)
// x in x0, lo in x1, hi in x2. Return x limited to [lo, hi].
        .section .text
        .global clamp
clamp:
        // Your code here
        mov     x0, 0
        ret
