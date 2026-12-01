// long latticePaths(long rows, long cols)
        .section .text
        .global latticePaths
        .equ    PATHS_STACK_BYTECOUNT, 48
latticePaths:
        cbz     x0, pathsOne            // a straight line
        cbz     x1, pathsOne
        stp     x29, x30, [sp, -PATHS_STACK_BYTECOUNT]!
        mov     x29, sp
        stp     x19, x20, [sp, 16]
        str     x21, [sp, 32]
        mov     x19, x0                 // rows
        mov     x20, x1                 // cols
        sub     x0, x19, 1
        bl      latticePaths            // first step down
        mov     x21, x0
        mov     x0, x19
        sub     x1, x20, 1
        bl      latticePaths            // first step right
        add     x0, x0, x21
        ldr     x21, [sp, 32]
        ldp     x19, x20, [sp, 16]
        ldp     x29, x30, [sp], PATHS_STACK_BYTECOUNT
        ret
pathsOne:
        mov     x0, 1
        ret
