// long alternatingSum(const long *arr, long n)
        .section .text
        .global alternatingSum
        .equ    ALT_STACK_BYTECOUNT, 32
alternatingSum:
        cbz     x1, altEmpty
        stp     x29, x30, [sp, -ALT_STACK_BYTECOUNT]!
        mov     x29, sp
        ldr     x2, [x0]
        str     x2, [sp, 16]            // keep arr[0] for after the call
        add     x0, x0, 8
        sub     x1, x1, 1
        bl      alternatingSum          // the rest, starting at arr[1]
        ldr     x2, [sp, 16]
        sub     x0, x2, x0              // arr[0] - rest
        ldp     x29, x30, [sp], ALT_STACK_BYTECOUNT
        ret
altEmpty:
        mov     x0, 0
        ret
