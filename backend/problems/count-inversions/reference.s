// long countInversions(const long *arr, long n)
        .section .text
        .global countInversions
countInversions:
        mov     x2, 0           // count
        mov     x3, 0           // i
inversionOuter:
        cmp     x3, x1
        b.ge    inversionDone
        ldr     x4, [x0, x3, lsl 3]     // arr[i]
        add     x5, x3, 1               // j
inversionInner:
        cmp     x5, x1
        b.ge    inversionNextI
        ldr     x6, [x0, x5, lsl 3]     // arr[j]
        cmp     x4, x6
        cinc    x2, x2, gt              // count += (arr[i] > arr[j])
        add     x5, x5, 1
        b       inversionInner
inversionNextI:
        add     x3, x3, 1
        b       inversionOuter
inversionDone:
        mov     x0, x2
        ret
