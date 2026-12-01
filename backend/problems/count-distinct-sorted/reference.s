// long countDistinct(const long *arr, long n)
        .section .text
        .global countDistinct
countDistinct:
        cbz     x1, distinctDone    // no elements: x0 = ... set below
        mov     x2, 1               // the first element is always new
        mov     x3, 1               // i
distinctLoop:
        cmp     x3, x1
        b.ge    distinctReturn
        sub     x4, x3, 1
        ldr     x5, [x0, x4, lsl 3]
        ldr     x6, [x0, x3, lsl 3]
        cmp     x5, x6
        cinc    x2, x2, ne          // a change of value: one more distinct
        add     x3, x3, 1
        b       distinctLoop
distinctReturn:
        mov     x0, x2
        ret
distinctDone:
        mov     x0, 0
        ret
