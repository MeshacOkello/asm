// long treeDepth(const long *left, const long *right, long node)
        .section .text
        .global treeDepth
        .equ    DEPTH_STACK_BYTECOUNT, 48
treeDepth:
        cmn     x2, 1
        b.eq    depthEmpty              // node == -1
        stp     x29, x30, [sp, -DEPTH_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        stp     x21, x22, [sp, 32]
        mov     x19, x0                 // left
        mov     x20, x1                 // right
        mov     x21, x2                 // node
        ldr     x2, [x19, x21, lsl 3]
        bl      treeDepth               // depth of the left subtree
        mov     x22, x0
        mov     x0, x19
        mov     x1, x20
        ldr     x2, [x20, x21, lsl 3]
        bl      treeDepth               // depth of the right subtree
        cmp     x0, x22
        csel    x0, x0, x22, gt
        add     x0, x0, 1               // 1 + the deeper one
        ldp     x21, x22, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], DEPTH_STACK_BYTECOUNT
        ret
depthEmpty:
        mov     x0, 0
        ret
