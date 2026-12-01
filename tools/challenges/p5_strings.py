"""String traversal: functions that read NUL-terminated byte strings.

Strings are compared and counted as bytes. Several tests use UTF-8 text, whose
bytes from 0x80 up are negative if loaded with a signed load such as ldrsb.
"""
import re
import string

from framework import LMAX, LMIN, M64, num, problem, s32, s64, text

ASCII = string.ascii_letters + string.digits + ' .,!?-_'
ACCENTED = 'éèüñçßø'
MIXED = ASCII + ACCENTED


def _sign(value):
    return (value > 0) - (value < 0)


def _length(r, most):
    return r.choice([r.randint(0, 6), r.randint(0, most)])


# --- Counting ---------------------------------------------------------------

def _count_char_input(r):
    s = text(r, _length(r, 300), r.choice([ASCII, MIXED, 'aab ']))
    data = s.encode()
    c = r.choice(data) if data and r.random() < 0.8 else r.randint(1, 255)
    return {'s': s, 'c': c}


problem(
    slug='count-char', title='Count a Character', difficulty='easy',
    tags=['strings', 'loops'],
    signature='long countChar(const char *s, long c)',
    intro='Write the function `countChar`, which returns how many bytes of the string `s` are equal to `c`. Count bytes, not characters: in UTF-8, `é` is the two bytes 0xC3 0xA9, and searching for 0xC3 finds it.',
    details='`c` is between 1 and 255. Compare it with each byte read as **unsigned**, so 0xC3 is 195, not -61.',
    hint='Return how many bytes of s equal c.',
    reference='''
countChar:
        mov     x2, 0           // count
countCharLoop:
        ldrb    w3, [x0], 1     // unsigned byte, then s++
        cbz     w3, countCharDone
        cmp     x3, x1
        cinc    x2, x2, eq
        b       countCharLoop
countCharDone:
        mov     x0, x2
        ret
''',
    oracle=lambda s, c: s.encode().count(c),
    edges=[
        ('two-ls', {'s': 'hello', 'c': ord('l')}),
        ('empty', {'s': '', 'c': ord('a')}),
        ('all', {'s': 'aaa', 'c': ord('a')}),
        ('case-matters', {'s': 'Hello', 'c': ord('h')}),
        ('utf8-lead-byte', {'s': 'héllo', 'c': 0xC3}),
        ('three-accents', {'s': 'é è ê', 'c': 0xC3}),
        ('utf8-second-byte', {'s': 'café', 'c': 0xA9}),
        ('spaces', {'s': 'a b c', 'c': ord(' ')}),
        ('long', {'s': 'abcd' * 250, 'c': ord('d')}),
        ('absent', {'s': 'xyz', 'c': 255}),
    ],
    gen=_count_char_input,
    mutants=[lambda s, c: s.encode().count(c) if c < 128 else 0,
             lambda s, c: s.lower().encode().count(bytes([c]).lower()[0]),
             lambda s, c: s.encode()[1:].count(c)],
)


def _words(s, separators=rb'[ \t\n]+'):
    return len([w for w in re.split(separators, s.encode()) if w])


def _words_input(r):
    pieces = []
    for _ in range(r.randint(0, 40)):
        pieces.append(text(r, r.randint(1, 8), string.ascii_letters + '.,'))
        pieces.append(text(r, r.randint(1, 3), ' \t\n' if r.random() < 0.5 else ' '))
    s = ''.join(pieces)
    if r.random() < 0.5:
        s = s.strip(' ') if r.random() < 0.5 else ' ' + s
    return {'s': s}


problem(
    slug='count-words', title='Count Words', difficulty='medium', tags=['strings', 'loops'],
    signature='long countWords(const char *s)',
    intro='Write the function `countWords`, which returns the number of words in `s`. A word is a run of one or more characters that are not whitespace; whitespace is a space, a tab (`\\t`) or a newline (`\\n`). Words can be separated by several whitespace characters, and the string can start or end with whitespace.',
    details='`s` holds at most 500 bytes.',
    hint='Return the number of words in s.',
    reference='''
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
''',
    oracle=_words,
    edges=[
        ('two', {'s': 'hello world'}),
        ('empty', {'s': ''}),
        ('only-spaces', {'s': '   '}),
        ('padded', {'s': '  two  words  '}),
        ('tab-and-newline', {'s': 'one\ttwo\nthree'}),
        ('one-letter', {'s': 'a'}),
        ('four', {'s': 'a b c d'}),
        ('trailing-newline', {'s': 'x\n'}),
        ('leading-space', {'s': ' leading'}),
        ('punctuation', {'s': 'Hello, world!'}),
    ],
    gen=_words_input,
    mutants=[lambda s: s.count(' ') + 1, lambda s: _words(s, rb' +'),
             lambda s: len(re.findall(rb'[^ \t\n]+[ \t\n]', s.encode()))],
)


# --- Comparing ----------------------------------------------------------------

def _compare_input(r):
    alphabet = r.choice([ASCII, MIXED, 'ab'])
    a = text(r, _length(r, 40), alphabet)
    kind = r.randrange(3)
    if kind == 0:
        b = a
    elif kind == 1 and a:
        cut = r.randrange(len(a) + 1)
        b = a[:cut] + text(r, r.randint(0, 5), alphabet)
    else:
        b = text(r, _length(r, 40), alphabet)
    return {'a': a, 'b': b} if r.random() < 0.5 else {'a': b, 'b': a}


def _compare(a, b):
    a, b = a.encode(), b.encode()
    return (a > b) - (a < b)


def _compare_signed(a, b):
    a = [x - 256 if x > 127 else x for x in a.encode()]
    b = [x - 256 if x > 127 else x for x in b.encode()]
    return (a > b) - (a < b)


def _compare_stop_at_shorter(a, b):
    a, b = a.encode(), b.encode()
    n = min(len(a), len(b))
    return _sign((a[:n] > b[:n]) - (a[:n] < b[:n]))


problem(
    slug='compare-strings', title='Compare Strings', difficulty='medium',
    tags=['strings', 'loops', 'comparisons'],
    signature='int compareStrings(const char *a, const char *b)',
    intro='Write the function `compareStrings`, which compares two strings in dictionary order, byte by byte, as `strcmp` does, but always returns exactly -1, 0 or 1. Find the first position where the strings differ: if the byte of `a` is smaller there, return -1; if larger, 1. A string that is a prefix of the other is smaller ("abc" < "abcd"), and equal strings give 0.',
    details='Compare bytes as **unsigned** values, so 0xC3 (the first byte of `é`) is greater than every ASCII byte. Each string holds at most 50 bytes.',
    hint='Return -1, 0 or 1, like the sign of strcmp(a, b).',
    reference='''
compareStrings:
compareLoop:
        ldrb    w2, [x0], 1
        ldrb    w3, [x1], 1
        cmp     w2, w3
        b.ne    compareDiffer   // includes one string ending first
        cbnz    w2, compareLoop // equal so far, and not the end
        mov     w0, 0
        ret
compareDiffer:
        mov     w0, 1
        mov     w4, -1
        csel    w0, w4, w0, lo  // unsigned lower: -1
        ret
''',
    oracle=_compare,
    edges=[
        ('less', {'a': 'apple', 'b': 'banana'}),
        ('greater', {'a': 'pear', 'b': 'peach'}),
        ('equal', {'a': 'same', 'b': 'same'}),
        ('prefix', {'a': 'abc', 'b': 'abcd'}),
        ('both-empty', {'a': '', 'b': ''}),
        ('unsigned-bytes', {'a': 'é', 'b': 'e'}),
        ('case', {'a': 'Zebra', 'b': 'apple'}),
        ('longer', {'a': 'abcd', 'b': 'abc'}),
        ('empty-first', {'a': '', 'b': 'a'}),
        ('empty-second', {'a': 'a', 'b': ''}),
    ],
    gen=_compare_input,
    mutants=[_compare_signed, lambda a, b: _sign(len(a.encode()) - len(b.encode())) or _compare(a, b),
             _compare_stop_at_shorter],
)


def _palindrome_input(r):
    half = text(r, _length(r, 250), r.choice([string.ascii_lowercase, 'ab', 'aA b']))
    kind = r.randrange(3)
    if kind == 0:
        s = half + half[::-1]
    elif kind == 1:
        s = half + text(r, 1, 'xyz') + half[::-1]
    else:
        s = half + text(r, r.randint(0, 3), 'abc')
    return {'s': s}


problem(
    slug='string-palindrome', title='Palindrome String', difficulty='medium',
    tags=['strings', 'loops'],
    signature='int isPalindrome(const char *s)',
    intro='Write the function `isPalindrome`, which returns 1 if `s` reads the same backward as forward, byte for byte, and 0 otherwise. Case and spaces count: "Aba" and "never odd or even" are not palindromes here. The empty string is a palindrome. Find the end of the string first, then compare from both ends toward the middle.',
    details='`s` holds at most 600 bytes, all ASCII.',
    hint='Return 1 if s equals its reverse, else 0.',
    reference='''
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
''',
    oracle=lambda s: int(s == s[::-1]),
    edges=[
        ('odd', {'s': 'racecar'}),
        ('even', {'s': 'abba'}),
        ('no', {'s': 'hello'}),
        ('empty', {'s': ''}),
        ('case-counts', {'s': 'Aba'}),
        ('one', {'s': 'a'}),
        ('two-different', {'s': 'ab'}),
        ('two-same', {'s': 'aa'}),
        ('spaces-count', {'s': 'never odd or even'}),
        ('differs-in-middle', {'s': 'abcxba'}),
        ('long', {'s': 'ab' * 150 + 'ba' * 150}),
    ],
    gen=_palindrome_input,
    mutants=[lambda s: int(s.lower() == s.lower()[::-1]),
             lambda s: int(s.replace(' ', '') == s.replace(' ', '')[::-1]),
             lambda s: int(s[1:] == s[1:][::-1])],
)


def _parse_input(r):
    value = num(r, LMIN, LMAX)
    digits = str(abs(value))
    if r.random() < 0.2:
        digits = '0' * r.randint(1, 3) + digits
    if value < 0:
        sign = '-'
    else:
        sign = r.choice(['', '', '+'])
    return {'s': sign + digits}


problem(
    slug='parse-integer', title='Parse an Integer', difficulty='medium',
    tags=['strings', 'loops', 'arithmetic'],
    signature='long parseInteger(const char *s)',
    intro="Write the function `parseInteger`, which converts a decimal string to a `long`, as `atol` does for well-formed input. The string is an optional `+` or `-` sign followed by one or more digits, with nothing before or after. Process the digits left to right: value = value × 10 + digit.",
    details='The value always fits in a `long`; `"-9223372036854775808"` is `LONG_MIN`. Leading zeros are allowed.',
    hint='Return the value of the decimal string s.',
    reference='''
parseInteger:
        mov     x1, 0           // value
        mov     x2, 0           // 1 if negative
        mov     x4, 10
        ldrb    w3, [x0]
        cmp     w3, 45          // '-'
        b.ne    parsePlus
        mov     x2, 1
        add     x0, x0, 1
        b       parseLoop
parsePlus:
        cmp     w3, 43          // '+'
        b.ne    parseLoop
        add     x0, x0, 1
parseLoop:
        ldrb    w3, [x0], 1
        cbz     w3, parseDone
        sub     x3, x3, 48      // digit value
        madd    x1, x1, x4, x3  // value = value * 10 + digit
        b       parseLoop
parseDone:
        cbz     x2, parseReturn
        neg     x1, x1          // wraps correctly for LONG_MIN too
parseReturn:
        mov     x0, x1
        ret
''',
    oracle=lambda s: int(s),
    edges=[
        ('positive', {'s': '123'}),
        ('negative', {'s': '-45'}),
        ('plus', {'s': '+7'}),
        ('zero', {'s': '0'}),
        ('minus-zero', {'s': '-0'}),
        ('long-max', {'s': str(LMAX)}),
        ('long-min', {'s': str(LMIN)}),
        ('leading-zeros', {'s': '000123'}),
        ('negative-zeros', {'s': '-000'}),
        ('2-to-32', {'s': '4294967296'}),
        ('ten', {'s': '10'}),
    ],
    gen=_parse_input,
    mutants=[lambda s: int(s.replace('+', '')) if '+' not in s else int(s[1:]) - 5 * 10 ** (len(s) - 1),
             lambda s: abs(int(s)), lambda s: s32(int(s))],
)


def _ends_input(r):
    alphabet = r.choice(['ab', string.ascii_lowercase + '.'])
    s = text(r, _length(r, 60), alphabet)
    kind = r.randrange(4)
    if kind == 0 and s:
        suffix = s[r.randrange(len(s) + 1):]
    elif kind == 1:
        suffix = text(r, r.randint(1, 4), alphabet) + s
    elif kind == 2 and s:
        suffix = s[:r.randint(1, len(s))]
    else:
        suffix = text(r, _length(r, 6), alphabet)
    return {'s': s, 'suffix': suffix}


def _ends_short(s, suffix):
    k = min(len(s), len(suffix))
    return int(k == 0 or s[len(s) - k:] == suffix[len(suffix) - k:])


problem(
    slug='ends-with', title='Ends With', difficulty='medium', tags=['strings', 'loops'],
    signature='int endsWith(const char *s, const char *suffix)',
    intro='Write the function `endsWith`, which returns 1 if the string `s` ends with the string `suffix`, and 0 otherwise. Every string ends with the empty string. A suffix longer than `s` cannot match. Find both lengths first, then compare the last bytes of `s` with `suffix`.',
    details='Each string holds at most 70 bytes.',
    hint='Return 1 if s ends with suffix, else 0.',
    reference='''
endsWith:
        mov     x2, x0          // find the end of s
endsLengthS:
        ldrb    w4, [x2], 1
        cbnz    w4, endsLengthS
        sub     x2, x2, x0
        sub     x2, x2, 1       // strlen(s)
        mov     x3, x1          // find the end of suffix
endsLengthSuffix:
        ldrb    w4, [x3], 1
        cbnz    w4, endsLengthSuffix
        sub     x3, x3, x1
        sub     x3, x3, 1       // strlen(suffix)
        cmp     x3, x2
        b.gt    endsNo          // longer than s
        add     x0, x0, x2
        sub     x0, x0, x3      // where suffix would start in s
endsCompare:
        ldrb    w4, [x1], 1
        cbz     w4, endsYes     // all of suffix matched
        ldrb    w5, [x0], 1
        cmp     w4, w5
        b.eq    endsCompare
endsNo:
        mov     w0, 0
        ret
endsYes:
        mov     w0, 1
        ret
''',
    oracle=lambda s, suffix: int(s.endswith(suffix)),
    edges=[
        ('yes', {'s': 'filename.s', 'suffix': '.s'}),
        ('no', {'s': 'filename.c', 'suffix': '.s'}),
        ('empty-suffix', {'s': 'abc', 'suffix': ''}),
        ('both-empty', {'s': '', 'suffix': ''}),
        ('suffix-longer', {'s': 's', 'suffix': 'abc.s'}),
        ('whole', {'s': 'abc', 'suffix': 'abc'}),
        ('one-longer', {'s': 'abc', 'suffix': 'xabc'}),
        ('overlap', {'s': 'aaa', 'suffix': 'aa'}),
        ('prefix-not-suffix', {'s': 'hello', 'suffix': 'he'}),
        ('empty-s', {'s': '', 'suffix': 'a'}),
    ],
    gen=_ends_input,
    mutants=[lambda s, suffix: int(s.startswith(suffix)), lambda s, suffix: int(suffix in s),
             _ends_short],
)


def _hex_input(r):
    value = r.getrandbits(r.randint(1, 64))
    digits = f'{value:x}'
    if r.random() < 0.3:
        digits = digits.zfill(r.randint(len(digits), 16))
    digits = ''.join(c.upper() if r.random() < 0.4 else c for c in digits)
    return {'s': digits}


def _hex_lower_only(s):
    value = 0
    for c in s:
        digit = ord(c) - 48 if c <= '9' else ord(c) - 87
        value = (value * 16 + digit) & M64
    return s64(value)


problem(
    slug='parse-hex', title='Parse Hexadecimal', difficulty='medium',
    tags=['strings', 'loops', 'bit-manipulation'],
    signature='long parseHex(const char *s)',
    intro='Write the function `parseHex`, which converts a string of hexadecimal digits to the 64-bit value it spells. Digits are `0`–`9` and `a`–`f` in either case, so "1A2b" is 0x1A2B. There is no `0x` prefix or sign. Each digit is worth 4 bits: shift the value left 4 and add the digit.',
    details='`s` holds 1 to 16 digits. Return the bit pattern as a `long`: "ffffffffffffffff" is -1.',
    hint='Return the value of the hexadecimal string s.',
    reference='''
parseHex:
        mov     x1, 0           // value
hexLoop:
        ldrb    w2, [x0], 1
        cbz     w2, hexDone
        cmp     w2, 57          // '9'
        b.le    hexDigit
        orr     w2, w2, 32      // fold A-F to a-f
        sub     w2, w2, 87      // 'a' - 10
        b       hexAdd
hexDigit:
        sub     w2, w2, 48      // '0'
hexAdd:
        lsl     x1, x1, 4
        orr     x1, x1, x2
        b       hexLoop
hexDone:
        mov     x0, x1
        ret
''',
    oracle=lambda s: s64(int(s, 16)),
    edges=[
        ('ff', {'s': 'ff'}),
        ('upper-ff', {'s': 'FF'}),
        ('zero', {'s': '0'}),
        ('mixed-case', {'s': '1A2b'}),
        ('all-ones', {'s': 'ffffffffffffffff'}),
        ('long-min', {'s': '8000000000000000'}),
        ('long-max', {'s': '7fffffffffffffff'}),
        ('2-to-32', {'s': '100000000'}),
        ('dead-beef', {'s': 'deadBEEF'}),
        ('leading-zeros', {'s': '0000000000000001'}),
        ('nine', {'s': '9'}),
        ('a', {'s': 'a'}),
        ('upper-f', {'s': 'F'}),
    ],
    gen=_hex_input,
    mutants=[_hex_lower_only, lambda s: int(s, 16) if s.isdigit() else 0,
             lambda s: s64(int(s[::-1], 16))],
)


# --- Searching ----------------------------------------------------------------

def _find_input(r):
    alphabet = r.choice(['ab', 'abc', string.ascii_lowercase + ' '])
    t = text(r, _length(r, 100), alphabet)
    kind = r.randrange(3)
    if kind == 0 and t:
        start = r.randrange(len(t))
        pattern = t[start:start + r.randint(1, 8)]
    elif kind == 1:
        pattern = text(r, r.randint(1, 4), alphabet)
    else:
        pattern = text(r, r.randint(0, 8), alphabet)
    return {'text': t, 'pattern': pattern}


problem(
    slug='find-substring', title='Find a Substring', difficulty='hard',
    tags=['strings', 'loops'],
    signature='long findSubstring(const char *text, const char *pattern)',
    intro='Write the function `findSubstring`, which returns the index of the first place `pattern` occurs in `text`, or -1 if it does not occur, as `strstr` would find it. The empty pattern occurs at index 0. Try each starting position in turn and compare the pattern there byte by byte.',
    details='`text` holds at most 100 bytes and `pattern` at most 8.',
    hint='Return the index of pattern in text, or -1.',
    reference='''
findSubstring:
        mov     x2, x0          // keep the start of text
findOuter:
        mov     x3, x0          // where this attempt reads text
        mov     x4, x1          // and the pattern
findInner:
        ldrb    w5, [x4], 1
        cbz     w5, findFound   // the whole pattern matched
        ldrb    w6, [x3], 1
        cmp     w5, w6
        b.eq    findInner
        ldrb    w6, [x0], 1     // mismatch: start one byte later,
        cbnz    w6, findOuter   //   unless text has ended
        mov     x0, -1
        ret
findFound:
        sub     x0, x0, x2      // index of the start
        ret
''',
    oracle=lambda text, pattern: text.find(pattern),
    edges=[
        ('found', {'text': 'hello world', 'pattern': 'world'}),
        ('missing', {'text': 'hello', 'pattern': 'xyz'}),
        ('empty-pattern', {'text': 'abc', 'pattern': ''}),
        ('empty-text', {'text': '', 'pattern': 'a'}),
        ('partial-match-first', {'text': 'aaab', 'pattern': 'ab'}),
        ('first-of-two', {'text': 'abcabc', 'pattern': 'abc'}),
        ('across', {'text': 'abcabc', 'pattern': 'cab'}),
        ('pattern-longer', {'text': 'ab', 'pattern': 'abc'}),
        ('at-the-end', {'text': 'abc', 'pattern': 'c'}),
        ('long-backtrack', {'text': 'a' * 90 + 'b', 'pattern': 'aaaaaaab'}),
        ('both-empty', {'text': '', 'pattern': ''}),
        ('case', {'text': 'Hello', 'pattern': 'hello'}),
    ],
    gen=_find_input,
    mutants=[lambda text, pattern: text.rfind(pattern), lambda text, pattern: text.find(pattern) + (pattern != '' and pattern in text),
             lambda text, pattern: text[:-1].find(pattern) if text else text.find(pattern)],
)


def _anagram_input(r):
    alphabet = r.choice(['ab', 'abc', string.ascii_lowercase])
    a = text(r, _length(r, 200), alphabet)
    kind = r.randrange(3)
    letters = list(a)
    r.shuffle(letters)
    b = ''.join(letters)
    if kind == 1 and b:
        i = r.randrange(len(b))
        b = b[:i] + r.choice(alphabet) + b[i + 1:]
    elif kind == 2:
        b = text(r, _length(r, 200), alphabet)
    return {'a': a, 'b': b} if r.random() < 0.5 else {'a': b, 'b': a}


problem(
    slug='anagram-check', title='Anagrams', difficulty='hard',
    tags=['strings', 'stack-frames', 'arrays'],
    signature='int isAnagram(const char *a, const char *b)',
    intro='Write the function `isAnagram`, which returns 1 if `b` is a rearrangement of `a`, using each letter exactly as many times, and 0 otherwise. "listen" and "silent" are anagrams; "aab" and "abb" are not. Keep 26 counters in an array on the stack: add one for each letter of `a`, subtract one for each letter of `b`, and check that every counter ends at 0.',
    details='Both strings hold only lowercase letters `a`–`z`, at most 200 of them. Restore `sp` before you return.',
    hint='Return 1 if b is a rearrangement of a, else 0.',
    reference='''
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
''',
    oracle=lambda a, b: int(sorted(a) == sorted(b)),
    edges=[
        ('listen', {'a': 'listen', 'b': 'silent'}),
        ('apple', {'a': 'apple', 'b': 'papel'}),
        ('different', {'a': 'rat', 'b': 'car'}),
        ('both-empty', {'a': '', 'b': ''}),
        ('extra-letter', {'a': 'ab', 'b': 'abb'}),
        ('same-sum', {'a': 'ad', 'b': 'bc'}),
        ('same-letters-other-counts', {'a': 'aab', 'b': 'abb'}),
        ('reversed', {'a': 'abc', 'b': 'cba'}),
        ('one', {'a': 'a', 'b': 'a'}),
        ('one-empty', {'a': 'a', 'b': ''}),
        ('long', {'a': 'abcdefghij' * 20, 'b': 'jihgfedcba' * 20}),
    ],
    gen=_anagram_input,
    mutants=[lambda a, b: int(len(a) == len(b) and sum(map(ord, a)) == sum(map(ord, b))),
             lambda a, b: int(len(a) == len(b) and set(a) == set(b)),
             lambda a, b: int(set(a) == set(b))],
)


def _hash(s, signed=False, start=0, order=False):
    h = start
    for byte in s.encode():
        if signed and byte > 127:
            byte -= 256
        h = (h + byte * 31) if order else (h * 31 + byte)
        h &= M64
    return s64(h)


problem(
    slug='string-hash', title='String Hash', difficulty='easy', tags=['strings', 'loops'],
    signature='long stringHash(const char *s)',
    intro='Write the function `stringHash`, which computes the polynomial hash Java uses for strings, over the bytes of `s`: start with h = 0, and for each byte `c`, in order, set h = h × 31 + c. The arithmetic wraps around as `mul` and `add` do, keeping only the low 64 bits.',
    details='Read each byte as **unsigned** (0 to 255). `s` holds at most 1000 bytes.',
    hint='Return the hash h = h*31 + c over the bytes of s.',
    reference='''
stringHash:
        mov     x1, 0           // h
        mov     x2, 31
hashLoop:
        ldrb    w3, [x0], 1     // zero-extended into x3
        cbz     w3, hashDone
        madd    x1, x1, x2, x3  // h = h * 31 + c
        b       hashLoop
hashDone:
        mov     x0, x1
        ret
''',
    oracle=_hash,
    edges=[
        ('empty', {'s': ''}),
        ('one', {'s': 'a'}),
        ('two', {'s': 'ab'}),
        ('hello', {'s': 'hello'}),
        ('utf8', {'s': 'é'}),
        ('wraps', {'s': 'The quick brown fox jumps over the lazy dog'}),
        ('high-bytes', {'s': 'ñandú'}),
        ('long', {'s': 'x' * 1000}),
    ],
    gen=lambda r: {'s': text(r, _length(r, 1000) if r.random() < 0.5 else _length(r, 30), MIXED)},
    mutants=[lambda s: _hash(s, signed=True), lambda s: _hash(s, start=1), lambda s: _hash(s, order=True)],
)


PAIRS = {')': '(', ']': '[', '}': '{'}


def _balanced(s):
    stack = []
    for c in s:
        if c in '([{':
            stack.append(c)
        elif c in PAIRS:
            if not stack or stack.pop() != PAIRS[c]:
                return 0
    return int(not stack)


def _balanced_count(s):
    depth = 0
    for c in s:
        depth += c in '([{'
        depth -= c in ')]}'
        if depth < 0:
            return 0
    return int(depth == 0)


def _balanced_input(r):
    kind = r.randrange(3)
    if kind == 0:
        pairs = ['()', '[]', '{}']
        s = ''
        stack = []
        for _ in range(r.randint(0, 140)):
            if stack and r.random() < 0.45:
                s += stack.pop()
            elif r.random() < 0.1:
                s += r.choice('ab ')
            else:
                p = r.choice(pairs)
                s += p[0]
                stack.append(p[1])
        s += ''.join(reversed(stack))
        if r.random() < 0.5 and s:
            i = r.randrange(len(s))
            s = s[:i] + r.choice('()[]{}') + s[i + 1:]
        return {'s': s}
    if kind == 1:
        depth = r.randint(1, 150)
        p = r.choice(['()', '[]', '{}'])
        return {'s': p[0] * depth + p[1] * (depth - r.choice([0, 0, 1]))}
    return {'s': text(r, _length(r, 60), '()[]{}a')}


problem(
    slug='balanced-brackets', title='Balanced Brackets', difficulty='hard',
    tags=['strings', 'stack-frames'],
    signature='int isBalanced(const char *s)',
    intro='Write the function `isBalanced`, which returns 1 if the brackets `()`, `[]` and `{}` in `s` are balanced, and 0 otherwise. Balanced means every closing bracket closes the most recent bracket still open, of the same kind, and no bracket is left open at the end: "([]{})" is balanced, but "([)]", ")(" and "((" are not. Other characters are ignored. Keep the open brackets on a stack: a buffer on the machine stack works well.',
    details='`s` holds at most 300 bytes. Restore `sp` before you return.',
    hint='Return 1 if the brackets in s are balanced, else 0.',
    reference='''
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
''',
    oracle=_balanced,
    edges=[
        ('pair', {'s': '()'}),
        ('nested-kinds', {'s': '([]{})'}),
        ('crossed', {'s': '([)]'}),
        ('left-open', {'s': '('}),
        ('empty', {'s': ''}),
        ('closed-first', {'s': ')('}),
        ('with-text', {'s': 'a(b)c'}),
        ('deep', {'s': '{[()()]}'}),
        ('extra-open', {'s': '((()'}),
        ('extra-close', {'s': '())'}),
        ('lone-close', {'s': ']'}),
        ('wrong-kind', {'s': '(]'}),
        ('very-deep', {'s': '[' * 150 + ']' * 150}),
    ],
    gen=_balanced_input,
    mutants=[_balanced_count, lambda s: int(sum(c in '([{' for c in s) == sum(c in ')]}' for c in s)),
             lambda s: _balanced(''.join(c for c in s if c in '()'))],
)


def _prefix_input(r):
    alphabet = r.choice(['ab', string.ascii_lowercase, MIXED])
    a = text(r, _length(r, 60), alphabet)
    if r.random() < 0.6 and a:
        cut = r.randrange(len(a) + 1)
        b = a[:cut] + text(r, r.randint(0, 6), alphabet)
    else:
        b = text(r, _length(r, 60), alphabet)
    return {'a': a, 'b': b}


def _common_prefix(a, b):
    a, b = a.encode(), b.encode()
    n = 0
    while n < len(a) and n < len(b) and a[n] == b[n]:
        n += 1
    return n


problem(
    slug='common-prefix', title='Common Prefix Length', difficulty='easy',
    tags=['strings', 'loops'],
    signature='long commonPrefixLength(const char *a, const char *b)',
    intro='Write the function `commonPrefixLength`, which returns how many bytes at the start of `a` and `b` are the same: the length of their longest common prefix. "flower" and "flow" share 4; "dog" and "racecar" share none. Count bytes: `é` and `è` share their first byte.',
    details='Each string holds at most 70 bytes.',
    hint='Return the length of the longest common prefix of a and b.',
    reference='''
commonPrefixLength:
        mov     x2, 0           // bytes matched
prefixLoop:
        ldrb    w3, [x0, x2]
        ldrb    w4, [x1, x2]
        cbz     w3, prefixDone  // a ended
        cmp     w3, w4          // differ, or b ended
        b.ne    prefixDone
        add     x2, x2, 1
        b       prefixLoop
prefixDone:
        mov     x0, x2
        ret
''',
    oracle=_common_prefix,
    edges=[
        ('flower', {'a': 'flower', 'b': 'flow'}),
        ('none', {'a': 'dog', 'b': 'racecar'}),
        ('equal', {'a': 'same', 'b': 'same'}),
        ('empty', {'a': '', 'b': 'abc'}),
        ('almost', {'a': 'abc', 'b': 'abd'}),
        ('later-matches', {'a': 'abcdef', 'b': 'abcxef'}),
        ('one-each', {'a': 'a', 'b': 'a'}),
        ('shared-utf8-byte', {'a': 'é', 'b': 'è'}),
        ('second-empty', {'a': 'abc', 'b': ''}),
    ],
    gen=_prefix_input,
    mutants=[lambda a, b: sum(x == y for x, y in zip(a.encode(), b.encode())),
             lambda a, b: min(len(a.encode()), len(b.encode())), lambda a, b: _common_prefix(a, b) + 1],
)


def _identifier(s, digit_first=False, dollar=False, empty=False):
    if not s:
        return int(empty)
    extra = '$' if dollar else ''
    first = string.ascii_letters + '_' + extra + (string.digits if digit_first else '')
    rest = string.ascii_letters + string.digits + '_' + extra
    return int(s[0] in first and all(c in rest for c in s[1:]))


def _identifier_input(r):
    alphabet = r.choice([string.ascii_letters + string.digits + '_',
                         string.ascii_letters + string.digits + '_@[`{$- é'])
    s = text(r, _length(r, 30), alphabet)
    if r.random() < 0.3 and s:
        s = r.choice('_aZ9') + s[1:]
    return {'s': s}


problem(
    slug='valid-identifier', title='Valid C Identifier', difficulty='medium',
    tags=['strings', 'comparisons'],
    signature='int isIdentifier(const char *s)',
    intro='Write the function `isIdentifier`, which returns 1 if `s` is a valid C identifier and 0 otherwise. An identifier is non-empty; its first character is a letter (`a`–`z` or `A`–`Z`) or an underscore; and each later character is a letter, a digit or an underscore. Keywords such as `int` count as identifiers here.',
    details='`s` holds at most 40 bytes, which may include any printable ASCII and UTF-8 letters such as `é` (not allowed in an identifier).',
    hint='Return 1 if s is a valid C identifier, else 0.',
    reference='''
isIdentifier:
        ldrb    w1, [x0], 1
        cbz     w1, identifierNo        // empty
        cmp     w1, 95                  // '_'
        b.eq    identifierRest
        orr     w2, w1, 32              // fold upper case to lower case
        sub     w2, w2, 97
        cmp     w2, 25
        b.hi    identifierNo            // not a letter
identifierRest:
        ldrb    w1, [x0], 1
        cbz     w1, identifierYes
        cmp     w1, 95
        b.eq    identifierRest
        sub     w2, w1, 48
        cmp     w2, 9
        b.ls    identifierRest          // a digit
        orr     w2, w1, 32
        sub     w2, w2, 97
        cmp     w2, 25
        b.ls    identifierRest          // a letter
identifierNo:
        mov     w0, 0
        ret
identifierYes:
        mov     w0, 1
        ret
''',
    oracle=_identifier,
    edges=[
        ('word', {'s': 'count'}),
        ('underscore-digit', {'s': '_tmp1'}),
        ('digit-first', {'s': '1st'}),
        ('empty', {'s': ''}),
        ('hyphen', {'s': 'my-var'}),
        ('underscore', {'s': '_'}),
        ('capital', {'s': 'A'}),
        ('mixed', {'s': 'Z9_z'}),
        ('space', {'s': 'a b'}),
        ('dollar-first', {'s': '$x'}),
        ('dollar-later', {'s': 'x$'}),
        ('accent', {'s': 'é'}),
        ('at-sign', {'s': 'abc@'}),
        ('bracket', {'s': '[x'}),
        ('backtick', {'s': '`x'}),
        ('at-first', {'s': '@x'}),
        ('brace', {'s': 'x{'}),
        ('keyword', {'s': 'int'}),
    ],
    gen=_identifier_input,
    mutants=[lambda s: _identifier(s, digit_first=True), lambda s: _identifier(s, empty=True),
             lambda s: _identifier(s, dollar=True)],
)
