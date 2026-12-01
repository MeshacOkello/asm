// long floorLog2(long n)
        .section .text
        .global floorLog2
floorLog2:
        clz     x0, x0          // leading zeros
        mov     x1, 63
        sub     x0, x1, x0      // 63 - leading zeros
        ret
