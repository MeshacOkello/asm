// long celsiusToFahrenheit(long c)
        .section .text
        .global celsiusToFahrenheit
celsiusToFahrenheit:
        mov     x1, 9
        mul     x0, x0, x1      // c * 9
        mov     x1, 5
        sdiv    x0, x0, x1      // / 5, truncated toward zero
        add     x0, x0, 32
        ret
