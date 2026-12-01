// long fibFrom(long a, long b, long n)
// a in x0, b in x1, n in x2. Return f(n), with f(0) = a, f(1) = b; recurse twice.
        .section .text
        .global fibFrom
fibFrom:
        // Your code here
        mov     x0, 0
        ret
