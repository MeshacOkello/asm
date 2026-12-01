// long fibonacci(long n)
        .section .text
        .global fibonacci
fibonacci:
        mov     x1, 0           // F(i)
        mov     x2, 1           // F(i + 1)
fibLoop:
        cbz     x0, fibDone
        add     x3, x1, x2      // F(i + 2)
        mov     x1, x2
        mov     x2, x3
        sub     x0, x0, 1
        b       fibLoop
fibDone:
        mov     x0, x1
        ret
