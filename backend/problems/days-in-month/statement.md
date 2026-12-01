Write the function `daysInMonth`, which returns the number of days in a month of the Gregorian calendar. Months are numbered 1 (January) to 12 (December). April, June, September and November have 30 days; February has 29 in a leap year and 28 otherwise; every other month has 31. A year is a leap year if it is divisible by 4, except that a year divisible by 100 is not, unless it is also divisible by 400.

```c
long daysInMonth(long month, long year);
```

The arguments arrive as the calling convention places them: `month` in `x0` and `year` in `x1`. `month` is between 1 and 12, and `year` is between 1 and 10⁹. Return the result in `x0`.

## Examples

```
daysInMonth(1, 2023)  returns 31
daysInMonth(2, 2023)  returns 28
daysInMonth(2, 2024)  returns 29
daysInMonth(4, 2024)  returns 30
daysInMonth(2, 1900)  returns 28
```
