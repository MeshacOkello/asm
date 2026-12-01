// void reverseArray(long *arr, long n)
        .section .text
        .global reverseArray
reverseArray:
        cmp     x1, 1
        b.le    reverseDone             // 0 or 1 elements: nothing to do
        add     x2, x0, x1, lsl 3
        sub     x2, x2, 8               // x2 = &arr[n - 1]
reverseLoop:
        cmp     x0, x2
        b.hs    reverseDone             // the two pointers met
        ldr     x3, [x0]
        ldr     x4, [x2]
        str     x4, [x0], 8             // swap, and move both pointers inward
        str     x3, [x2], -8
        b       reverseLoop
reverseDone:
        ret
