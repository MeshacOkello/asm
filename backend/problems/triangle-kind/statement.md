Write the function `triangleKind`, which classifies three side lengths. Return 0 if they do not form a triangle, 1 if the triangle is equilateral (three equal sides), 2 if it is isosceles (exactly two equal sides) and 3 if it is scalene (no equal sides). The sides form a triangle only when the sum of every two of them is **strictly** greater than the third; that also rules out zero and negative lengths.

```c
long triangleKind(long a, long b, long c);
```

The arguments arrive as the calling convention places them: `a` in `x0`, `b` in `x1` and `c` in `x2`. Each argument is between -10⁹ and 10⁹. Return the result in `x0`.

## Examples

```
triangleKind(3, 4, 5)  returns 3
triangleKind(2, 2, 3)  returns 2
triangleKind(5, 5, 5)  returns 1
triangleKind(1, 2, 3)  returns 0
triangleKind(1, 1, 5)  returns 0
```
