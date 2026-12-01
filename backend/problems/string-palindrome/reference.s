// int isPalindrome(const char *s)
        .section .text
        .global isPalindrome
isPalindrome:
        mov     x1, x0          // x1 finds the NUL
palindromeEnd:
        ldrb    w2, [x1], 1
        cbnz    w2, palindromeEnd
        sub     x1, x1, 2       // the last byte (before s when s is empty)
palindromeLoop:
        cmp     x0, x1
        b.hs    palindromeYes   // the ends met
        ldrb    w2, [x0], 1
        ldrb    w3, [x1], -1
        cmp     w2, w3
        b.ne    palindromeNo
        b       palindromeLoop
palindromeYes:
        mov     w0, 1
        ret
palindromeNo:
        mov     w0, 0
        ret
