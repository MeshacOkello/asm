// long maxSubarraySum(const long *arr, long n)
        .section .text
        .global maxSubarraySum
maxSubarraySum:
        ldr     x2, [x0]        // best so far
        mov     x3, x2          // best run ending here
        mov     x4, 1           // i
kadaneLoop:
        cmp     x4, x1
        b.ge    kadaneDone
        ldr     x5, [x0, x4, lsl 3]
        add     x6, x3, x5      // extend the run
        cmp     x6, x5
        csel    x3, x6, x5, gt  // or start again at this element
        cmp     x3, x2
        csel    x2, x3, x2, gt
        add     x4, x4, 1
        b       kadaneLoop
kadaneDone:
        mov     x0, x2
        ret
