// long binarySearch(const long *arr, long n, long value)
        .section .text
        .global binarySearch
binarySearch:
        mov     x3, 0           // lo
        sub     x4, x1, 1       // hi
searchLoop:
        cmp     x3, x4
        b.gt    searchMissing   // empty range
        add     x5, x3, x4
        asr     x5, x5, 1       // mid = (lo + hi) / 2
        ldr     x6, [x0, x5, lsl 3]
        cmp     x6, x2
        b.eq    searchFound
        b.lt    searchRight
        sub     x4, x5, 1       // arr[mid] > value: hi = mid - 1
        b       searchLoop
searchRight:
        add     x3, x5, 1       // arr[mid] < value: lo = mid + 1
        b       searchLoop
searchFound:
        mov     x0, x5
        ret
searchMissing:
        mov     x0, -1
        ret
