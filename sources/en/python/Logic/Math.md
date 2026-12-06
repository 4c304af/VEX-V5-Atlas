---
title: Math | VEX V5 - Python API
description: Explore the Python API reference for the math module with VEX V5. Find detailed descriptions for functions, usage, and examples.
---

```{highlight} python
:linenothreshold: 5
```
# Math

```{contents}
:local: true
```

## Introduction

Math includes both built-in Python functions and the full <code>math</code> module, which is automatically available in VEXcode V5. These tools allow you to perform everything from basic arithmetic to advanced trigonometry, rounding, and logarithmic operations.

Use these functions and constants to calculate positions, angles, distances, and other numeric values for your robot. You can also convert between degrees and radians, evaluate expressions, and work with special values like infinity and NaN.

Below is a list of available math functions, constants, and utilities:

**Built-in Functions – Common math tools included with Python.**  
- [<code>abs</code>](#abs) – Returns the absolute value of a number.  
- [<code>round</code>](#round) – Rounds a number to a specified number of decimal places.  
- [<code>min</code>](#min) – Returns the smallest of the input values.  
- [<code>max</code>](#max) – Returns the largest of the input values.  
- [<code>sum</code>](#sum) – Adds up all values in an iterable.  
- [<code>divmod</code>](#divmod) – Returns the quotient and remainder as a tuple.  
- [<code>pow</code>](#pow) – Raises a number to a power, optionally with a modulus.  
- [<code>int</code>](#int) – Converts a value to an integer.  
- [<code>float</code>](#float) – Converts a value to a floating-point number.  

**Constants – Predefined values from the <code>math</code> module.**  
- [<code>math.pi</code>](#pi) – The constant π (pi).  
- [<code>math.e</code>](#e) – Euler’s number, base of the natural log.  

**Trigonometry – Calculate angles and relationships between sides.**  
- [<code>math.sin</code>](#sin) – Sine of an angle in radians.  
- [<code>math.cos</code>](#cos) – Cosine of an angle in radians.  
- [<code>math.tan</code>](#tan) – Tangent of an angle in radians.  
- [<code>math.atan</code>](#atan) – Arctangent of a value in radians.  
- [<code>math.atan2</code>](#atan2) – Arctangent of y/x in radians, considering the quadrant.  
- [<code>math.asin</code>](#asin) – Arcsine of a value in radians.  
- [<code>math.acos</code>](#acos) – Arccosine of a value in radians.  
- [<code>math.degrees</code>](#degrees) – Converts radians to degrees.  
- [<code>math.radians</code>](#radians) – Converts degrees to radians.  

**Rounding & Absolute Value – Adjust precision or direction.**  
- [<code>math.ceil</code>](#ceil) – Rounds up to the nearest integer.  
- [<code>math.floor</code>](#floor) – Rounds down to the nearest integer.  
- [<code>math.trunc</code>](#trunc) – Removes the decimal portion.  
- [<code>math.fabs</code>](#fabs) – Returns the absolute value as a float.  

**Exponents & Logarithms – Power, root, and log calculations.**  
- [<code>math.pow</code>](#pow) – Raises a number to a power.  
- [<code>math.sqrt</code>](#sqrt) – Returns the square root.  
- [<code>math.exp</code>](#exp) – Calculates e to the power of x.  
- [<code>math.log</code>](#log) – Calculate the logarithm of x.

**Floating Point Operations – Inspect or decompose float values.**  
- [<code>math.modf</code>](#modf) – Returns the fractional and integer parts of a float.  
- [<code>math.frexp</code>](#frexp) – Decomposes a number into mantissa and exponent.  
- [<code>math.fmod</code>](#fmod) – Remainder with sign of the dividend.  
- [<code>math.copysign</code>](#copysign) – Returns a value with the sign of another.  
- [<code>math.ldexp</code>](#ldexp) – Computes <code>x * (2 ** exp)</code>.  

## Built-In Functions

Python provides several built-in functions that allow you to perform mathematical operations inside your project.

### abs

<code>abs</code> returns the absolute value of a number, removing any negative sign.


**Usage:**<br>
<code>abs(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | An integer or float. |

```python
# Get the absolute value of -10
abs_result = abs(-10)
brain.screen.print(abs_result)

# abs_result = 10
```

### round

```{vexcode_new}
id: v5_logic_round
```

<code>round</code> rounds a number to a specified number of decimal places.

**Usage:**<br>
<code>round(x, ndigits)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | An integer or float. |
| <code>ndigits</code>         | Optional. The number of decimal places to round to. The default is 0. |

```python
# Round 5.7 to the nearest integer
round_int_result = round(5.7)
brain.screen.print(round_int_result)

# round_int_result = 6
```

```python
# Round 3.14159 to 2 decimal places
round_result = round(3.14159, 2)
brain.screen.print(round_result, precision=2)

# round_result = 3.14
```

### min

<code>min</code> returns the smallest value from multiple arguments or an iterable.

**Usage:**<br>
<code>min(arg1, arg2, ...)</code> or <code>min(sequence)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>arg1</code>, <code>arg2</code>, ...         | The numbers to compare. |
| <code>sequence</code>         | A list, tuple, or other sequence containing numbers. |

```python
# Get the smallest number from 3, 7, and 1
min_result = min(3, 7, 1)
brain.screen.print(min_result)

# min_result = 1
```

```python
# Get the smallest value from a list
min_list_result = min([10, 4, 25, 1])
brain.screen.print(min_list_result)

# min_list_result = 1
```

### max

<code>max</code> returns the largest value from multiple arguments or an iterable.

**Usage:**<br>
<code>max(arg1, arg2, ...)</code> or <code>max(sequence)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>arg1</code>, <code>arg2</code>, ...         | The numbers to compare. |
| <code>sequence</code>         | A list, tuple, or other sequence containing numbers. |

```python
# Get the largest number from 3, 7, and 1
max_result = max(3, 7, 1)
brain.screen.print(max_result)

# max_result = 7
```

```python
# Get the largest value from a list
max_list_result = max([10, 4, 25, 1])
brain.screen.print(max_list_result)

# max_list_result = 25
```

### sum

<code>sum</code> adds up all values in an iterable, with an optional starting value.

**Usage:**<br>
<code>sum(sequence, start)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>sequence</code>         | A list, tuple, or other sequence containing numbers. |
| <code>start</code>         | Optional. A value to add to the sum. Default is 0. |

```python
# Calculate the sum of a list of numbers
sum_result = sum([1, 2, 3, 4, 5])
brain.screen.print(sum_result)

# sum_result = 15
```

```python
# Calculate the sum of a list with a starting value of 10
sum_with_start = sum([1, 2, 3], 10)
brain.screen.print(sum_with_start)

# sum_with_start = 16
```

### divmod

<code>divmod</code> returns a tuple containing the quotient and remainder of a division operation.

**Usage:**<br>
<code>divmod(a, b)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>a</code>         | The dividend. |
| <code>b</code>         | The divisor. |

```python
# Perform integer division and remainder of 10 / 3
divmod_result = divmod(10, 3)
brain.screen.print(divmod_result)

# divmod_result = (3, 1)
```

### pow

```{vexcode}
id: iq_logic_power
```

<code>pow</code> raises a number to a power and optionally performs a modulus operation.

**Usage:**<br>
<code>pow(x, y, mod)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | The base number. |
| <code>y</code>         | 	The exponent. |
| <code>mod</code>         | Optional. A modulus value. If provided, returns <code>(x ** y) % mod</code>. |

```python
# Calculate 2 raised to the power of 3
pow_result = pow(2, 3)
brain.screen.print(pow_result)

# pow_result = 8
```

### int

<code>int</code> converts a number or string into an integer. It also supports base conversion when converting from a string.

**Usage:**<br>
<code>int(x, base)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A number, string, or other object to convert. |
| <code>base</code>         | Optional. The number base to use for conversion. Default is 10. |

```python
# Convert a float to an integer to get rid of decimals
price = 19.99
price_int = int(price)
brain.screen.print("{} coins".format(price_int))

# Output: 19 coins
```

```python
# Convert a string into an integer to use in calculations
user_input = "55"
user_number = int(user_input)
brain.screen.print(user_number * 2)

# Output: 110
```

### float

<code>float</code> converts a number or string into a floating-point number.

**Usage:**<br>
<code>float(x)</code>

| Parameter | Description |
| --------- | ----------- |
|  <code>x</code>         | A number, string, or other object to convert. |

```python
# Convert division result to a float
num_apples = 6
num_people = 2
apples_per_person = float(num_apples) / num_people
robot.screen.print(apples_per_person)

# Output: 3.00
```

```python
# Convert a string into a float to use in calculations
user_input = "23.4"
user_number = float(user_input)
robot.screen.print(user_number * 3)

# Output: 70.20
```

## Math Module

The <code>math</code> module in MicroPython provides additional methods for performing common mathematical calculations. These methods include trigonometric, logarithmic, and other numerical operations.

The <code>math</code> module is imported by default in VEXcode.

### Constants

Constants are predefined values that remain fixed during a project. They can be used in calculations without requiring any definition or assignment.

#### pi

<code>pi</code> gives the mathematical constant π, the ratio of a circle’s circumference to its diameter.

**Usage:**<br>
<code>math.pi</code>

```python
# Calculate the area of a circle with radius 5 using pi
circle_area = math.pi * 5 * 5
brain.screen.print(circle_area, precision=2)

# circle_area = 78.54
```

#### e

<code>e</code> gives the base of the natural logarithm.

**Usage:**<br>
<code>math.e</code>

```python
# Calculate e raised to the power of 2
e_power = math.pow(math.e, 2)
brain.screen.print(e_power, precision=2)

# e_power = 7.39
```

### Trigonometry 

#### sin

```{vexcode_new}
id: v5_logic_sin
```

<code>sin</code> calculates the sine of an angle in radians and returns a float.

**Usage:**<br>
<code>math.sin(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer representing an angle in radians. |

```python
# Calculate the sine of 
# 30 degrees in radians
result = math.sin(math.radians(30))
brain.screen.print(result, precision=2)

# result = 0.50
```

#### cos

```{vexcode_new}
id: v5_logic_cos
```

<code>cos</code> calculates the cosine of an angle in radians and returns a float.

**Usage:**<br>
<code>math.cos(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer representing an angle in radians. |

```python
# Calculate the cosine of 
# 60 degrees in radians
result = math.cos(math.radians(60))
brain.screen.print(result, precision=2)

# result = 0.50
```

#### tan

```{vexcode_new}
id: v5_logic_tan
```

<code>tan</code> calculates the tangent of an angle in radians and returns a float.

**Usage:**<br>
<code>math.tan(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer representing an angle in radians. |

```python
# Calculate the tangent of 
# 45 degrees in radians
result = math.tan(math.radians(45))
brain.screen.print(result)

# result = 1.00
```

#### asin

```{vexcode_new}
id: v5_logic_asin
```

<code>asin</code> calculates the inverse sine (arc sine) of a number and returns a float representing the angle in radians.

**Usage:**<br>
<code>math.asin(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer between -1 and 1. |

```python
# Calculate the arc sine 
# of 0.5 in degrees
result = math.degrees(math.asin(0.5))
brain.screen.print(result)

# result = 30.00
```

#### acos

```{vexcode_new}
id: v5_logic_acos
```

<code>acos</code> calculates the inverse cosine (arc cosine) of a number and returns a float representing the angle in radians.

**Usage:**<br>
<code>math.acos(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer between -1 and 1. |

```python
# Calculate the arc cosine 
# of 0.5 in degrees
result = math.degrees(math.acos(0.5))
brain.screen.print(result)

# result = 60.00
```

#### atan

```{vexcode_new}
id: v5_logic_atan
```

<code>atan</code> calculates the inverse tangent (arc tangent) of a number and returns a float representing the angle in radians.

**Usage:**<br>
<code>math.atan(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer. |

```python
# Calculate the arc tangent 
# of 1 in degrees
arc_tan = math.atan(1.0)
result = math.degrees(arc_tan)
brain.screen.print(result)

# result = 45.00
```

#### atan2

```{vexcode_new}
id: v5_logic_atan2
```

<code>atan2</code> calculates the principal value of the inverse tangent of y/x and returns a float representing the angle in radians.

**Usage:**<br>
<code>math.atan2(y, x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>y</code>         | A float or integer representing the y-coordinate. |
| <code>x</code>         | A float or integer representing the x-coordinate. |

```python
# Calculate the inverse tangent 
# of 1/1 in degrees
atan2 = math.atan2(1.0, 1.0)
result = math.degrees(atan2)
brain.screen.print(result)

# result = 45.00
```

#### degrees

<code>degrees</code> converts an angle from radians to degrees and returns a float.

**Usage:**<br>
<code>math.degrees(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer representing an angle in radians. |

```python
# Convert pi radians to degrees
degrees_result = math.degrees(math.pi)
brain.screen.print(degrees_result)

# degrees_result = 180.00
```

#### radians

<code>radians</code> converts an angle from degrees to radians as a float.

**Usage:**<br>
<code>math.radians(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer representing an angle in degrees. |

```python
# Convert 180 degrees to radians
radians_result = math.radians(180)
brain.screen.print(radians_result, precision=2)

# radians_result = 3.14
```

### Rounding & Absolute Values

#### ceil

```{vexcode_new}
id: v5_logic_ceil
```

<code>ceil</code> rounds a number up to the nearest integer.

**Usage:**<br>
<code>math.ceil(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer to be rounded up. |

```python
# Round 3.7 up to the nearest integer
ceil_result = math.ceil(3.7)
brain.screen.print(ceil_result)

# ceil_result = 4
```

#### floor

```{vexcode_new}
id: v5_logic_floor
```

<code>floor</code> rounds a number down to the nearest integer.

**Usage:**<br>
<code>math.floor(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer to be rounded down. |

```python
# Round 3.7 down to the nearest integer
floor_result = math.floor(3.7)
brain.screen.print(floor_result)

# floor_result = 3
```

#### trunc

<code>trunc</code> removes the decimal part of a number without rounding.

**Usage:**<br>
<code>math.trunc(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float to be truncated. |

```python
# Remove the decimal part of 3.7
trunc_result = math.trunc(3.7)
brain.screen.print(trunc_result)

# trunc_result = 3
```

#### fabs

```{vexcode_new}
id: v5_logic_abs
```

<code>fabs</code> returns the absolute value of a number as a float.

**Usage:**<br>
<code>math.fabs(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer. |

```python
# Get the absolute value of -3.7
fabs_result = math.fabs(-3.7)
brain.screen.print(fabs_result, precision=1)

# fabs_result = 3.7
```

### Exponents & Logarithms

#### log

```{vexcode_new}
id: v5_logic_log
```

<code>log</code> calculates the logarithm of a number and returns a float.

**Usage:**<br>
<code>math.log(x, base)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A positive float or integer. |
| <code>base</code>         | Optional. The logarithm base to use. By default this is the natural logarithm. |

```python
# Calculate the natural logarithm
# (base e) of 7.389056
log_result = math.log(7.389056)
brain.screen.print(log_result)

# log_result = 2.00
```

```python
# Calculate the log base 2 of 8
log_result = math.log(8, 2)
brain.screen.print(log_result)

# log_result = 3.00
```

#### pow  

```{vexcode_new}
id: v5_logic_power
```

<code>pow</code> raises x to the power of y and returns a float, even if both inputs are integers.

**Usage:**<br>
<code>math.pow(x, y)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer base. |
| <code>y</code>         | A float or integer exponent. |

```python
# Calculate 2 raised to the power of 3
power_result = math.pow(2, 3)
brain.screen.print(power_result)

# power_result = 8.00
```

#### sqrt

```{vexcode_new}
id: v5_logic_sqrt
```

<code>sqrt</code> calculates the square root of a number and returns a float, even for perfect squares.

**Usage:**<br>
<code>math.sqrt(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A non-negative float or integer. |

```python
# Calculate the square root of 16
square_root = math.sqrt(16)
brain.screen.print(square_root)

# square_root = 4.00
```

#### exp

```{vexcode_new}
id: v5_logic_exponent
```

<code>exp</code> calculates the exponential of a number and returns a float.

**Usage:**<br>
<code>math.exp(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer. |

```python
# Calculate e raised to the power of 1
exp_result = math.exp(1)
brain.screen.print(exp_result, precision=2)

# exp_result = 2.72
```

### Floating Point Operations

#### modf  
<code>modf</code> decomposes a number into its fractional and integer parts and returns a tuple <code>(fractional part, integer part)</code>, both as floats.

**Usage:**<br>
<code>math.modf(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer to decompose. |

```python
# Decompose 3.14159 into fractional and integer parts
fractional_part, integer_part = math.modf(3.14159)
brain.screen.print(fractional_part, precision=2)

brain.screen.print(integer_part)

# fractional_part = 0.14
# integer_part = 3
```

#### frexp  
<code>frexp</code> decomposes a number into its mantissa and exponent and returns a tuple <code>(mantissa, exponent)</code>, where the mantissa is a float and the exponent is an integer.

**Usage:**<br>
<code>math.frexp(x)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | A float or integer to decompose. |

```python
# Decompose 16 into its mantissa and exponent
mantissa, exponent = math.frexp(16)
brain.screen.print(mantissa, precision=2)

brain.screen.print(exponent)

# mantissa = 0.50
# exponent = 5
```

#### fmod

<code>fmod</code> returns the remainder of division while keeping the sign of the dividend (<code>x</code>).

**Usage:**<br>
<code>math.fmod(x, y)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | The dividend. |
| <code>y</code>         | The divisor. |

```python
# Calculate remainder of 10 / 3
# that preserves the sign of 10
fmod_result = math.fmod(10, 3)
brain.screen.print(fmod_result)

# fmod_result = 1
```

#### copysign

<code>copysign</code> returns x with the sign of <code>y</code>.

**Usage:**<br>
<code>math.copysign(x, y)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | The value to modify. |
| <code>y</code>         | The value whose sign will be copied. |

```python
# Return -10 with the sign of 3 (positive)
copysign_result = math.copysign(-10, 3)
brain.screen.print(copysign_result)

# copysign_result = 10
```

#### ldexp

<code>ldexp</code> computes <code>x * (2 ** exp)</code>, which is equivalent to <code>x * 2<sup>exp</sup></code>.

**Usage:**<br>
<code>math.ldexp(x, exp)</code>

| Parameter | Description |
| --------- | ----------- |
| <code>x</code>         | The base value. |
| <code>exp</code>         | The exponent. |

```python
# Compute 3 * (2 ** 4)
ldexp_result = math.ldexp(3, 4)
brain.screen.print(ldexp_result)

# ldexp_result = 48
```