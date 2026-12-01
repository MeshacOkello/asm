// int clampToByte(int x)
        .section .text
        .global clampToByte
clampToByte:
        cmp     w0, 0
        csel    w0, wzr, w0, lt // below 0: 0
        mov     w1, 255
        cmp     w0, w1
        csel    w0, w1, w0, gt  // above 255: 255
        ret
