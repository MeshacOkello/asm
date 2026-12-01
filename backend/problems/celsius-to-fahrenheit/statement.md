Write the function `celsiusToFahrenheit`, which converts a whole-number temperature in degrees Celsius to Fahrenheit, exactly as the C expression `c * 9 / 5 + 32` does: multiply by 9 first, then divide by 5 with C's division, which truncates toward zero, then add 32.

```c
long celsiusToFahrenheit(long c);
```

`c` arrives in `x0`. `c` is between -10¹⁷ and 10¹⁷. Return the result in `x0`.

## Examples

```
celsiusToFahrenheit(100)  returns 212
celsiusToFahrenheit(0)    returns 32
celsiusToFahrenheit(-40)  returns -40
celsiusToFahrenheit(37)   returns 98
celsiusToFahrenheit(-17)  returns 2
```
