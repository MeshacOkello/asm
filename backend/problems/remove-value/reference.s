// long removeValue(long *arr, long n, long value)
        .section .text
        .global removeValue
removeValue:
        mov     x3, 0           // write index
        mov     x4, 0           // read index
removeLoop:
        cmp     x4, x1
        b.ge    removeDone
        ldr     x5, [x0, x4, lsl 3]
        cmp     x5, x2
        b.eq    removeSkip      // drop this one
        str     x5, [x0, x3, lsl 3]
        add     x3, x3, 1
removeSkip:
        add     x4, x4, 1
        b       removeLoop
removeDone:
        mov     x0, x3
        ret
