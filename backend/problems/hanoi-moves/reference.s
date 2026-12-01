// long hanoiMoves(long n)
        .section .text
        .global hanoiMoves
        .equ    HANOI_STACK_BYTECOUNT, 16
hanoiMoves:
        cbz     x0, hanoiZero           // no disks, no moves
        stp     x29, x30, [sp, -HANOI_STACK_BYTECOUNT]!
        mov     x29, sp
        sub     x0, x0, 1
        bl      hanoiMoves              // moves for n - 1 disks
        lsl     x0, x0, 1
        add     x0, x0, 1               // twice that, plus the largest disk
        ldp     x29, x30, [sp], HANOI_STACK_BYTECOUNT
hanoiZero:
        ret
