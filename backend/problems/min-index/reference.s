// long minIndex(const long *arr, long n)
        .section .text
        .global minIndex
minIndex:
        ldr     x2, [x0]        // smallest so far: arr[0]
        mov     x3, 0           // its index
        mov     x4, 1           // i
minLoop:
        cmp     x4, x1
        b.ge    minDone
        ldr     x5, [x0, x4, lsl 3]
        cmp     x5, x2
        b.ge    minNext         // not strictly smaller: keep the first
        mov     x2, x5
        mov     x3, x4
minNext:
        add     x4, x4, 1
        b       minLoop
minDone:
        mov     x0, x3
        ret
