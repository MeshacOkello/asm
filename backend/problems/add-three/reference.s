// long addThree(long a, long b, long c)
        .section .text
        .global addThree
addThree:
        add     x0, x0, x1      // a + b
        add     x0, x0, x2      // (a + b) + c
        ret
