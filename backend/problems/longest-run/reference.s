// long longestRun(const long *arr, long n)
        .section .text
        .global longestRun
longestRun:
        cbz     x1, runEmpty
        mov     x2, 1           // longest so far
        mov     x3, 1           // length of the current block
        ldr     x4, [x0]        // the current block's value
        mov     x5, 1           // i
runLoop:
        cmp     x5, x1
        b.ge    runDone
        ldr     x6, [x0, x5, lsl 3]
        cmp     x6, x4
        b.ne    runReset
        add     x3, x3, 1       // the block grows
        b       runBest
runReset:
        mov     x3, 1           // a new block starts
        mov     x4, x6
runBest:
        cmp     x3, x2
        csel    x2, x3, x2, gt
        add     x5, x5, 1
        b       runLoop
runDone:
        mov     x0, x2
        ret
runEmpty:
        mov     x0, 0
        ret
