// long distanceSquared(long x1, long y1, long x2, long y2)
        .section .text
        .global distanceSquared
// square(v): v * v
square:
        mul     x0, x0, x0
        ret

        .equ    DISTANCE_STACK_BYTECOUNT, 32
distanceSquared:
        stp     x29, x30, [sp, -DISTANCE_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        sub     x19, x3, x1             // dy, kept across the call
        sub     x0, x2, x0              // dx
        bl      square
        mov     x20, x0                 // dx * dx
        mov     x0, x19
        bl      square
        add     x0, x0, x20
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], DISTANCE_STACK_BYTECOUNT
        ret
