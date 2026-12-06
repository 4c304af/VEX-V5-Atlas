---
title: Custom String Formatting | VEX V5 - Python API
description: Explore the Python API reference for custom string formatting with VEX V5. Find detailed descriptions for formatting text and displaying it on the screen.
---


```{highlight} python
:linenothreshold: 5
```

# String Formatting

```{contents}
:local: true
```

<!-- Complete
<div class="completeCallout bg-success">
    <h3 class="text-white"><svg xmlns="http://www.w3.org/2000/svg" width="2em" height="2em" viewBox="0 0 24 24"
            fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"
            class="text-white">
            <polyline points="20 6 9 17 4 12"></polyline>
        </svg>
        Complete</h3>
</div> -->

## Introduction

The <code>.format()</code> method in Python is used to create strings that include variables, expressions, or values. This method replaces curly brace placeholders <code>{}</code> in a string with values provided inside <code>.format()</code>.

```python
x = 1
y = 5

# Display the variables using .format()
print("Position: ({}, {})".format(x, y))
```

```python
# Display a calculation using .format()
print("Sum: {}".format(5 + 3))
```

```python
wait(1, SECONDS)
# Display the time using .format()
print("Time: {}".format(timer.time(SECONDS)))
```

**Formatting Numbers with <code>.format</code> – Insert values and expressions into a string.**  
- [<code>:.xf</code>](#fixed-decimal-places) – Sets the number of decimal places to show.  
- [<code>round</code>](#rounding-numbers) – Rounds a number to a given number of decimal places.  
- [<code>:,</code>](#thousands-separator) – Adds commas as thousands separators.  
- [<code>:.x%</code>](#percentage) – Converts a decimal to a percentage with x decimal places.  
- [<code>:#x</code>](#hexadecimal) – Formats a number as hexadecimal.  
- [<code>:b</code>](#binary) – Formats a number as binary.

**Combining Strings – Combine text and values.**  
- [<code>.format()</code>](#using-format) – Combine strings and variables in a single expression.  
- [<code>+ operator</code>](#-operator) – Concatenate strings manually with optional type conversion.

**String Methods – Change the case of text.**  
- [<code>upper()</code>](#upper) – Converts all characters to uppercase.  
- [<code>lower()</code>](#lower) – Converts all characters to lowercase.

**Checking for Substrings – Test for presence or position of text.**  
- [<code>in</code>](#in) – Checks if a word exists in a string.  
- [<code>startswith()</code>](#startswith) – Checks if a string begins with a given value.  
- [<code>endswith()</code>](#endswith) – Checks if a string ends with a given value.

**Escape Sequences – Format output with special characters.**  
- [<code>\n</code>](#new-line) – Adds a line break (new line).  
- [<code>\t</code>](#tab-spacing) – Adds a tab space between items.

## Formatting Numbers with <code>.format</code>

<code>.format</code> can be used to control how numbers appear, including decimal places, rounding, and other formatting styles such as:

### Fixed Decimal Places

<code>.xf</code> controls how many decimal places a number is displayed with.

**Usage:**<br>
<code>:.xf</code>

| Parameters       | Description                                                                 |
|:------------------: | :-----------------------------------------------------------------------------|
| <code>x</code> | The amount of decimal places to show. |

```python
# Display pi with 2 decimal places
pi = 3.1415926535
console.print("Pi: {:.2f}".format(pi))
# Output: Pi: 3.14
```

### Rounding Numbers

<code>round</code> rounds a number to a specific number of decimal places before formatting.

**Usage:**<br>
<code>round(number, x)</code>

| Parameters       | Description                                                                 |
|:------------------: | :-----------------------------------------------------------------------------|
| <code>number</code> | The number to round. |
| <code>x</code> | The amount of decimal places to round to. |

```python
# Display a value rounded to only 2 decimal places
value = 5.6789
console.print("Rounded: {}".format(round(value, 2)))
# Output: Rounded: 5.68
```

### Thousands Separator

<code>:,</code> inserts commas as thousands separators to make large numbers more readable.

**Usage:**<br>
<code>:,</code>

| Parameters | Description |
|:-|--|
|  | This format specifier has no parameters. |

```python
# Display a large number separated with commas
number = 1234567
print("Formatted: ")
print("{:,}".format(number))
# Output: Formatted: 1,234,567
```

### Percentage

<code>:.x%</code> formats decimal values as percentages by multiplying the value by 100 and adding a percent sign.

**Usage:**<br>
<code>:.x%</code>

| Parameters       | Description                                                                 |
|:------------------: | :-----------------------------------------------------------------------------|
| <code>x</code> | The amount of decimal places to show. |

```python
def main():
    # Display a converted decimal to a percentage
    value = 0.875
    console.print("Score: {:.1%}".format(value))
    # Output: Score: 87.5%

# Start threads — Do not delete
start_thread(main)
```

### Hexadecimal

<code>:#x</code> converts numbers to hexadecimal.

**Usage:**<br>
<code>:#x</code>

| Parameters | Description |
|:-|--|
|  | This format specifier has no parameters. |

```python
def main():
    # Convert 255 to hexadecimal
    number = 255
    console.print("Hex: {:#x}".format(number))
    # Output: Hex: 0xff

# Start threads — Do not delete
start_thread(main)
```

### Binary

<code>:b</code> converts numbers to binary (base 2).

**Usage:**<br>
<code>:b</code>

| Parameters | Description |
|:-|--|
|  | This format specifier has no parameters. |

```python
def main():
    # Convert 3 to binary
    console.print("Binary: {:b}".format(3))
    # Output: Binary: 11

# Start threads — Do not delete
start_thread(main)
```

## Combining Strings

You can combine (or concatenate) strings using two approaches:

### Using <code>.format</code>

Insert values directly into the string using <code>{}</code>.

```python
def main():
    # Display an answer based on the given emotion
    emotion = "good"
    console.print("I'm {}, you?".format(emotion))

# Start threads — Do not delete
start_thread(main)
```

### + Operator

Join multiple parts by using <code>+</code>.

**Note:** Non-strings must first be converted to strings using <code>str()</code>.

```python
def main():
    # Display the x and y values
    x = 10
    y = 20
    console.print("X: " + str(x) + ", Y: " + str(y))

# Start threads — Do not delete
start_thread(main)
```

## String Methods

Python provides built-in methods for modifying and checking strings.

### upper

<code>upper</code> converts all letters in a string to uppercase.

**Usage:**<br>
<code>upper()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

```python
def main():
    # Capitalize a string with .upper()
    message = "vexcode"
    console.print(message.upper())  # Output: VEXCODE

# Start threads — Do not delete
start_thread(main)
```

### lower

<code>lower</code> converts all letters in a string to lowercase.

**Usage:**<br>
<code>lower()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

```python
def main():
    # Make a string lowercase with .lower()
    message = "VEXCODE"
    console.print(message.lower())  # Output: vexcode

# Start threads — Do not delete
start_thread(main)
```

## Checking for Substrings

### in

<code>in</code> is a keyword that returns a Boolean indicating whether a substring (word or piece of text) exists in a string.
- <code>True</code> – The word exists in the string.
- <code>False</code> – The word does not exist in the string.

```python
def main():
    message = "Hey everyone!"
    if "Hey" in message:
        console.print("Hello!")

# Start threads — Do not delete
start_thread(main)
```

### startswith

<code>startswith</code> returns a Boolean indicating whether a string begins with a given value.
- <code>True</code> – The word starts the string.
- <code>False</code> – The word does not start the string.

**Usage:**<br>
<code>startswith(substring)</code>

| Parameters | Description |
|:-|--|
| <code>substring</code> | The substring to check for at the beginning of the string. |

```python
def main():
    # Check for 'V5' at the start of a string
    message = "V5 Robot"

    if message.startswith("V5"):
        console.print("V5 first!")

# Start threads — Do not delete
start_thread(main)
```

### endswith

<code>endswith</code> returns a Boolean indicating whether a string ends with a given value.
- <code>True</code> – The word ends the string.
- <code>False</code> – The word does not end the string.

**Usage:**<br>
<code>endswith(substring)</code>

| Parameters | Description |
|:-|--|
| <code>substring</code> | The substring to check for at the end of the string. |

```python
def main():
    # Check for `Robot` at the end of a string
    message = "V5 Robot"

    if message.endswith("Robot"):
        console.print("Robot last!")

# Start threads — Do not delete
start_thread(main)
```

## Escape Sequences

Escape sequences are special characters used inside strings to format text output.

### New Line 

<code>\n</code> moves text to a new line when printing.

```python
def main():
    # Display text on two lines
    console.print("First line\nSecond line")

# Start threads — Do not delete
start_thread(main)
```

### Tab Spacing

<code>\t</code> inserts a tab space between words or numbers.

```python
def main():
    # Display the quantity of disks
    quantity = 2
    console.print("Disks:\t", quantity)

# Start threads — Do not delete
start_thread(main)
```