// void sortArray(long *arr, long n)
        .section .text
        .global sortArray
sortArray:
        mov     x2, 1                   // i
sortOuter:
        cmp     x2, x1
        b.ge    sortDone
        ldr     x3, [x0, x2, lsl 3]     // key = arr[i]
        sub     x4, x2, 1               // j = i - 1
sortInner:
        cmp     x4, 0
        b.lt    sortPlace
        ldr     x5, [x0, x4, lsl 3]
        cmp     x5, x3
        b.le    sortPlace               // arr[j] <= key: key goes after it
        add     x6, x4, 1
        str     x5, [x0, x6, lsl 3]     // arr[j + 1] = arr[j]
        sub     x4, x4, 1
        b       sortInner
sortPlace:
        add     x6, x4, 1
        str     x3, [x0, x6, lsl 3]     // arr[j + 1] = key
        add     x2, x2, 1
        b       sortOuter
sortDone:
        ret
