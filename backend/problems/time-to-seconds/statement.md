Write the function `toSeconds`, which converts a duration given in days, hours, minutes and seconds into a number of seconds. A day has 24 hours, an hour 60 minutes and a minute 60 seconds.

```c
long toSeconds(long days, long hours, long minutes, long seconds);
```

The arguments arrive as the calling convention places them: `days` in `x0`, `hours` in `x1`, `minutes` in `x2` and `seconds` in `x3`. Each argument is between 0 and 10¹². The parts need not be normalized: `hours` can be 25 and `minutes` can be 90. Return the result in `x0`.

## Examples

```
toSeconds(0, 0, 1, 30)  returns 90
toSeconds(1, 0, 0, 0)   returns 86400
toSeconds(0, 0, 0, 0)   returns 0
toSeconds(2, 3, 4, 5)   returns 183845
toSeconds(0, 25, 0, 0)  returns 90000
```
