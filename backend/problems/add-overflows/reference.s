// int addOverflows(long a, long b)
        .section .text
        .global addOverflows
addOverflows:
        adds    x2, x0, x1      // set the flags from a + b
        cset    w0, vs          // V: signed overflow
        ret
