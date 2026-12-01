Write the function `isPalindrome`, which returns 1 if `s` reads the same backward as forward, byte for byte, and 0 otherwise. Case and spaces count: "Aba" and "never odd or even" are not palindromes here. The empty string is a palindrome. Find the end of the string first, then compare from both ends toward the middle.

```c
int isPalindrome(const char *s);
```

`s` arrives in `x0`. `s` holds at most 600 bytes, all ASCII. Return the result in `w0`.

## Examples

```
isPalindrome("racecar")  returns 1
isPalindrome("abba")     returns 1
isPalindrome("hello")    returns 0
isPalindrome("")         returns 1
isPalindrome("Aba")      returns 0
```
