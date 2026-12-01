Write the function `isLeapYear`, which returns 1 if `year` is a leap year in the Gregorian calendar and 0 otherwise. A year is a leap year if it is divisible by 4, except that a year divisible by 100 is not, unless it is also divisible by 400.

```c
int isLeapYear(long year);
```

`year` arrives in `x0`. `year` is between 1 and 10⁹. Return the result in `w0`.

## Examples

```
isLeapYear(2024)  returns 1
isLeapYear(2023)  returns 0
isLeapYear(1900)  returns 0
isLeapYear(2000)  returns 1
isLeapYear(2100)  returns 0
```
