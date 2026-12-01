// void partitionBySign(long *arr, long n)
        .section .text
        .global partitionBySign
        .equ    PARTITION_BUFFER, 512   // room for 64 longs
partitionBySign:
        sub     sp, sp, PARTITION_BUFFER
        mov     x2, 0                   // elements copied to the buffer
        mov     x3, 0
partitionNegatives:
        cmp     x3, x1
        b.ge    partitionZerosStart
        ldr     x4, [x0, x3, lsl 3]
        cmp     x4, 0
        b.ge    partitionNegativesNext
        str     x4, [sp, x2, lsl 3]
        add     x2, x2, 1
partitionNegativesNext:
        add     x3, x3, 1
        b       partitionNegatives
partitionZerosStart:
        mov     x3, 0
partitionZeros:
        cmp     x3, x1
        b.ge    partitionPositivesStart
        ldr     x4, [x0, x3, lsl 3]
        cbnz    x4, partitionZerosNext
        str     x4, [sp, x2, lsl 3]
        add     x2, x2, 1
partitionZerosNext:
        add     x3, x3, 1
        b       partitionZeros
partitionPositivesStart:
        mov     x3, 0
partitionPositives:
        cmp     x3, x1
        b.ge    partitionCopyStart
        ldr     x4, [x0, x3, lsl 3]
        cmp     x4, 0
        b.le    partitionPositivesNext
        str     x4, [sp, x2, lsl 3]
        add     x2, x2, 1
partitionPositivesNext:
        add     x3, x3, 1
        b       partitionPositives
partitionCopyStart:
        mov     x3, 0
partitionCopy:
        cmp     x3, x1
        b.ge    partitionDone
        ldr     x4, [sp, x3, lsl 3]
        str     x4, [x0, x3, lsl 3]
        add     x3, x3, 1
        b       partitionCopy
partitionDone:
        add     sp, sp, PARTITION_BUFFER
        ret
