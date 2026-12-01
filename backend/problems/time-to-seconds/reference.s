// long toSeconds(long days, long hours, long minutes, long seconds)
        .section .text
        .global toSeconds
toSeconds:
        mov     x4, 24
        madd    x1, x0, x4, x1  // hours += days * 24
        mov     x4, 60
        madd    x2, x1, x4, x2  // minutes += hours * 60
        madd    x0, x2, x4, x3  // seconds += minutes * 60
        ret
