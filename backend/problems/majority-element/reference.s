// long majorityElement(const long *arr, long n)
        .section .text
        .global majorityElement
majorityElement:
        mov     x2, 0           // candidate
        mov     x3, 0           // votes
        mov     x4, 0           // i
voteLoop:
        cmp     x4, x1
        b.ge    voteDone
        ldr     x5, [x0, x4, lsl 3]
        cbnz    x3, voteCompare
        mov     x2, x5          // no votes left: a new candidate
voteCompare:
        cmp     x5, x2
        b.eq    voteFor
        sub     x3, x3, 1
        b       voteNext
voteFor:
        add     x3, x3, 1
voteNext:
        add     x4, x4, 1
        b       voteLoop
voteDone:
        mov     x0, x2
        ret
