// long countWords(const char *s)
        .section .text
        .global countWords
countWords:
        mov     x1, 0           // words
        mov     x2, 0           // 1 while inside a word
wordsLoop:
        ldrb    w3, [x0], 1
        cbz     w3, wordsDone
        cmp     w3, 32          // space
        b.eq    wordsSpace
        cmp     w3, 9           // tab
        b.eq    wordsSpace
        cmp     w3, 10          // newline
        b.eq    wordsSpace
        cbnz    x2, wordsLoop   // still in the same word
        mov     x2, 1           // a word starts here
        add     x1, x1, 1
        b       wordsLoop
wordsSpace:
        mov     x2, 0
        b       wordsLoop
wordsDone:
        mov     x0, x1
        ret
