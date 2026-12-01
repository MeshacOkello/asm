// int isBalanced(const char *s)
        .section .text
        .global isBalanced
        .equ    BRACKET_STACK, 512      // one byte per open bracket
isBalanced:
        sub     sp, sp, BRACKET_STACK
        mov     x1, 0                   // open brackets on the stack
bracketLoop:
        ldrb    w2, [x0], 1
        cbz     w2, bracketEnd
        cmp     w2, 40                  // (
        b.eq    bracketOpenParen
        cmp     w2, 91                  // [
        b.eq    bracketOpen
        cmp     w2, 123                 // {
        b.eq    bracketOpen
        cmp     w2, 41                  // )
        b.eq    bracketClose
        cmp     w2, 93                  // ]
        b.eq    bracketClose
        cmp     w2, 125                 // }
        b.eq    bracketClose
        b       bracketLoop             // any other character
bracketOpenParen:
        mov     w3, 41                  // push the closer we expect: )
        b       bracketPush
bracketOpen:
        add     w3, w2, 2               // ] and } are 2 after [ and {
bracketPush:
        strb    w3, [sp, x1]
        add     x1, x1, 1
        b       bracketLoop
bracketClose:
        cbz     x1, bracketNo           // nothing open
        sub     x1, x1, 1
        ldrb    w3, [sp, x1]            // pop the expected closer
        cmp     w3, w2
        b.ne    bracketNo
        b       bracketLoop
bracketEnd:
        cmp     x1, 0
        cset    w0, eq                  // balanced if nothing is left open
        b       bracketReturn
bracketNo:
        mov     w0, 0
bracketReturn:
        add     sp, sp, BRACKET_STACK
        ret
