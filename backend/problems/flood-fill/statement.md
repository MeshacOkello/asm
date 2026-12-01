`grid` holds a `rows`×`cols` picture in row-major order: the cell in row `r`, column `c` is `grid[r*cols + c]`. Write the function `floodFill`, which does what a paint program's bucket tool does: the cell at (`row`, `col`), and every cell connected to it through up, down, left and right neighbours holding the same original value, is set to `color`. Diagonal neighbours are not connected. Fill **recursively**: set a cell, then fill from each of its four neighbours that is inside the grid and still holds the original value. If the cell already holds `color`, nothing changes; check that first, or the recursion never ends.

```c
void floodFill(long *grid, long rows, long cols, long row, long col, long color);
```

The arguments arrive as the calling convention places them: `grid` in `x0`, `rows` in `x1`, `cols` in `x2`, `row` in `x3`, `col` in `x4` and `color` in `x5`. `rows` and `cols` are between 1 and 6, `row` and `col` are inside the grid, and `color` is between 0 and 3. The recursion can nest up to 36 calls deep, so keep each frame small. The function returns nothing.

## Examples

```
floodFill([1, 1, 0, 1, 0, 0, 1, 1, 1], 3, 3, 0, 0, 2)  grid becomes [2, 2, 0, 2, 0, 0, 2, 2, 2]
floodFill([1, 1, 1, 1], 2, 2, 1, 1, 1)                 changes nothing
floodFill([0], 1, 1, 0, 0, 3)                          grid becomes [3]
floodFill([1, 0, 0, 1], 2, 2, 0, 0, 2)                 grid becomes [2, 0, 0, 1]
floodFill([0, 0, 1, 0, 0], 1, 5, 0, 4, 3)              grid becomes [0, 0, 1, 3, 3]
```
