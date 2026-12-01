Count the paths through a grid from the top-left corner to a point `rows` steps down and `cols` steps right, when each step goes one place down or one place right. Write the function `latticePaths` **recursively**: when `rows` or `cols` is 0 there is exactly one path (a straight line); otherwise every path starts with a step down or a step right, so the count is latticePaths(rows − 1, cols) + latticePaths(rows, cols − 1).

```c
long latticePaths(long rows, long cols);
```

The arguments arrive as the calling convention places them: `rows` in `x0` and `cols` in `x1`. `rows` and `cols` are at least 0, and `rows + cols` is at most 9. Return the result in `x0`.

## Examples

```
latticePaths(2, 2)  returns 6
latticePaths(1, 1)  returns 2
latticePaths(0, 5)  returns 1
latticePaths(4, 0)  returns 1
latticePaths(0, 0)  returns 1
```
