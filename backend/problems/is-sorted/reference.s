// int isSorted(const long *arr, long n)
        .section .text
        .global isSorted
isSorted:
        mov     x2, 1           // i
sortedLoop:
        cmp     x2, x1
        b.ge    sortedYes
        sub     x3, x2, 1
        ldr     x4, [x0, x3, lsl 3]     // arr[i - 1]
        ldr     x5, [x0, x2, lsl 3]     // arr[i]
        cmp     x4, x5
        b.gt    sortedNo
        add     x2, x2, 1
        b       sortedLoop
sortedYes:
        mov     w0, 1
        ret
sortedNo:
        mov     w0, 0
        ret
