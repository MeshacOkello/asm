// int isAnagram(const char *a, const char *b)
        .section .text
        .global isAnagram
        .equ    ANAGRAM_COUNTS, 208     // 26 longs, rounded up to 16 bytes
isAnagram:
        sub     sp, sp, ANAGRAM_COUNTS
        mov     x2, 0
anagramClear:
        str     xzr, [sp, x2, lsl 3]
        add     x2, x2, 1
        cmp     x2, 26
        b.lt    anagramClear
anagramCountA:
        ldrb    w3, [x0], 1
        cbz     w3, anagramCountB
        sub     x3, x3, 97              // 'a' is counter 0
        ldr     x4, [sp, x3, lsl 3]
        add     x4, x4, 1
        str     x4, [sp, x3, lsl 3]
        b       anagramCountA
anagramCountB:
        ldrb    w3, [x1], 1
        cbz     w3, anagramCheck
        sub     x3, x3, 97
        ldr     x4, [sp, x3, lsl 3]
        sub     x4, x4, 1
        str     x4, [sp, x3, lsl 3]
        b       anagramCountB
anagramCheck:
        mov     x2, 0
anagramCheckLoop:
        ldr     x4, [sp, x2, lsl 3]
        cbnz    x4, anagramNo
        add     x2, x2, 1
        cmp     x2, 26
        b.lt    anagramCheckLoop
        mov     w0, 1
        b       anagramReturn
anagramNo:
        mov     w0, 0
anagramReturn:
        add     sp, sp, ANAGRAM_COUNTS
        ret
