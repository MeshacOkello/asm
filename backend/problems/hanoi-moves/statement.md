To move a tower of `n` disks in the Tower of Hanoi, you move the top n − 1 disks out of the way, move the largest disk, then move the n − 1 disks back on top of it. Write the function `hanoiMoves`, which counts the moves **recursively** from that description: moving 0 disks takes 0 moves, and moving `n` takes twice the moves for n − 1, plus one.

```c
long hanoiMoves(long n);
```

`n` arrives in `x0`. `n` is between 0 and 63, so the count fits in a `long`. Return the result in `x0`.

## Examples

```
hanoiMoves(0)   returns 0
hanoiMoves(1)   returns 1
hanoiMoves(3)   returns 7
hanoiMoves(10)  returns 1023
hanoiMoves(2)   returns 3
```
