// long triangleKind(long a, long b, long c)
        .section .text
        .global triangleKind
triangleKind:
        add     x3, x0, x1
        cmp     x3, x2
        b.le    triNone         // a + b <= c
        add     x3, x0, x2
        cmp     x3, x1
        b.le    triNone         // a + c <= b
        add     x3, x1, x2
        cmp     x3, x0
        b.le    triNone         // b + c <= a
        cmp     x0, x1
        b.ne    triAB
        cmp     x1, x2
        b.ne    triIsosceles    // a == b != c
        mov     x0, 1           // a == b == c
        ret
triAB:
        cmp     x0, x2          // a != b: is c equal to either?
        b.eq    triIsosceles
        cmp     x1, x2
        b.eq    triIsosceles
        mov     x0, 3
        ret
triIsosceles:
        mov     x0, 2
        ret
triNone:
        mov     x0, 0
        ret
