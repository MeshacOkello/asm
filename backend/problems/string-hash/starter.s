// long stringHash(const char *s)
// s in x0. Return the hash h = h*31 + c over the bytes of s.
        .section .text
        .global stringHash
stringHash:
        // Your code here
        mov     x0, 0
        ret
