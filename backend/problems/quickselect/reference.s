// long kthSmallest(long *arr, long n, long k)
        .section .text
        .global kthSmallest
kthSmallest:
        cmp     x1, 1
        b.le    kthOne                  // one element: it is the answer
        lsr     x3, x1, 1               // the middle element is the pivot
        sub     x4, x1, 1               // last index
        ldr     x5, [x0, x3, lsl 3]
        ldr     x6, [x0, x4, lsl 3]
        str     x6, [x0, x3, lsl 3]     // move the pivot to the end
        str     x5, [x0, x4, lsl 3]
        mov     x6, 0                   // p: where the next small element goes
        mov     x7, 0                   // i
kthPartition:
        cmp     x7, x4
        b.ge    kthPlace
        ldr     x8, [x0, x7, lsl 3]
        cmp     x8, x5
        b.ge    kthNext
        ldr     x9, [x0, x6, lsl 3]     // smaller than the pivot: swap to p
        str     x8, [x0, x6, lsl 3]
        str     x9, [x0, x7, lsl 3]
        add     x6, x6, 1
kthNext:
        add     x7, x7, 1
        b       kthPartition
kthPlace:
        ldr     x9, [x0, x6, lsl 3]
        str     x5, [x0, x6, lsl 3]     // the pivot belongs at index p
        str     x9, [x0, x4, lsl 3]
        cmp     x2, x6
        b.eq    kthPivot
        b.lt    kthLeft
        add     x0, x0, x6, lsl 3
        add     x0, x0, 8               // the part after the pivot
        sub     x1, x1, x6
        sub     x1, x1, 1
        sub     x2, x2, x6
        sub     x2, x2, 1
        b       kthSmallest             // a tail call: nothing to do after it
kthLeft:
        mov     x1, x6                  // the part before the pivot
        b       kthSmallest
kthPivot:
        mov     x0, x5
        ret
kthOne:
        ldr     x0, [x0]
        ret
