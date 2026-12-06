---
title: Console | VEX V5 - Python API
description: Explore the Python API reference for printing to the Console with VEX V5. Find information for printing, changing the text color, and clearing the Console.
---


```{highlight} python
:linenothreshold: 5
```

# Console

```{contents}
:local: true
```


## Introduction

The VEXcode V5 Console is displayed in the Monitor window within VEXcode. Console methods can display text, numbers, and variable values while a project is running. They can also clear the Console, read user input, and set the color of text printed after the color is changed.

When using VS Code, text-based Console output appears in the terminal instead of the VEXcode Console.

**Note:** When using the VEXcode Console, you must connect to the Console Serial Port before any output can be printed to the Console.

Below is a list of all methods:

**Actions — Output text or clear the Console.**
- [<code>print</code>](#print) — Displays text, numbers, or variable values in the Console or terminal.
- [<code>clear_console</code>](#clear_console) — Clears all rows in the Console.

**Getter — Read user input.**
- [<code>input</code>](#input) — Displays an optional prompt string, waits for user input, and returns the response as text.

**Mutator — Format printed text.**
- [<code>set_console_text_color</code>](#set_console_text_color) — Sets the color used for text printed in the Console.

## Actions

### print

```{vexcode_new}
id: v5_looks_console_print
```

<code>print</code> displays text, numbers, or variable values in the Console. In VS Code, <code>print</code> displays output in the terminal.

Use custom string formatting when you want a printed message to include values from your project, like a score, timer, or sensor reading. See the [String Formatting](Logic/Custom_formatting.md) page for more information.

By default, each <code>print()</code> statement ends with <code>\n</code>, which stands for a new line. This moves the cursor to the next line after the value is printed. The optional <code>end</code> parameter changes what is added after the printed value.

**Usage:**<br>
<code>print(value, end="\n")</code>

| Parameter | Description |
|--------------|-------------|
| <code>value</code> | The text, number, or variable value to display in the Console or terminal. |
| <code>end</code> | Optional. The text added after <code>value</code> is printed. The default is <code>"\n"</code>, which moves the cursor to the next line. Use <code>end=""</code> to keep the next printed value immediately after the previous value on the same line. Use another string, such as <code>end=", "</code>, to add text between printed values. |

```python
# Display two messages on separate lines
print("Hello, robot!")
print("This prints on the next line.")
```

![The VEXcode Console, showing the Console and the text "Hello, robot!" displayed on the first line and "This prints on the next line" on the line below it.](/_static/img/console_examples/python_print_1.png)

```python
# Display two messages on the same line
print("Hello,", end=" ")
print("robot!")
```

![The VEXcode Console, showing the Console and the text "Hello, robot!" displayed.](/_static/img/console_examples/print.png)

```python
# Print three colors on one line, separated by commas
colors = ["Red", "Green", "Blue"]

for color in colors:
    print(color, end=", ")
```

![The VEXcode Console, showing the Console and the text "Red, Green, Blue," displayed.](/_static/img/console_examples/python_print_2.png)

#### Escape Sequences

Escape sequences are short codes that can be printed with <code>print</code> to change how text appears in the Console.

Most projects should use [<code>set_console_text_color</code>](#set_console_text_color) to change text color and [<code>clear_console</code>](#clear_console) to clear the Console. Escape sequences are useful when you want to do those things directly inside a <code>print</code> statement.

To change the text color, print <code>\033</code> followed by a color code.

| Color | Escape sequence |
| :---: | :-------------- |
| Red | <code>\033[31m</code> |
| Green | <code>\033[32m</code> |
| Blue | <code>\033[34m</code> |
| Black | <code>\033[30m</code> |
| White | <code>\033[37m</code> |
| Yellow | <code>\033[33m</code> |
| Orange | <code>\033[91m</code> |
| Purple | <code>\033[35m</code> |
| Cyan | <code>\033[36m</code> |
| Transparent | <code>\033[97m</code> |

```python
# Print VEXcode in red
print("\033[31mVEXcode")
```

```python
# Print text in different colors
print("Default text color")
print("\033[31m")
print("Red text color")
```

![The VEXcode Console, showing the Console and blue-colored text saying "Default text color" displayed on the first line and red-colored "Red text color" on the second line.](/_static/img/console_examples/print_color.png)

To clear the entire Console with an escape sequence, print <code>\033[2J</code>. This also moves the cursor back to row 1.

```python
# Clear the Console after two seconds
print("VEXcode")
wait(2, SECONDS)
print("\033[2J")
```

### clear_console

```{vexcode_new}
id: v5_looks_console_clear_console
```

<code>clear_console</code> clears all rows from the Console.

**Usage:**<br>
<code>clear_console()</code>

| Parameters | Description |
|:-|--|
|            | This method has no parameters. |

```python
# Display text, then clear it after two seconds
print("This will disappear...")
wait(2, SECONDS)
clear_console()
```

## Getter

### input

```{vexcode_new}
id: v5_console_input
```

<code>input</code> displays an optional prompt string, waits for the user to enter a response, then returns that response as text.

The project pauses at <code>input()</code> until a response is entered in the Console. In VS Code, the response is entered in the terminal.

The value returned by <code>input()</code> is always text. To use the response as a number, convert it first with <code>int()</code> or <code>float()</code>.

**Usage:**<br>
<code>input(prompt)</code>

| Parameter | Description |
|:-|--|
| <code>prompt</code> | Optional. A string to display in the Console or terminal before waiting for a response. If no prompt is included, no message is displayed before waiting. |

```python
# Ask for a name, then print a greeting
answer = input("What's your name?")
print("Hello, " + answer)
```

![The VEXcode Console, showing the Console and the text "What's your name?" followed by ">>> VEX" and beneath it, "Hello VEX"](/_static/img/console_examples/input_1.png)

```python
# Ask for a number, then use it in math
answer = input("Enter a number:")
number = float(answer)
print(number + 1)
```

![The VEXcode Console, showing the Console and the text "Enter a number:" followed by ">>> 4" and beneath it, "5.0"](/_static/img/console_examples/input_2.png)

## Mutator

### set_console_text_color

```{vexcode_new}
id: v5_looks_set_console_text_color
```

<code>set_console_text_color</code> sets the color used for text printed in the Console after this method is used. At the start of a project, the Console text color is set to <code>BLUE</code>.

This method changes text color in the VEXcode Console. In VS Code, terminal color support can vary by terminal.

**Usage:**<br>
<code>set_console_text_color(color)</code>

| Parameter | Description |
|--------------|-------------|
| <code>color</code> | The color to use for text printed in the Console:<ul><li><code>Color.BLACK</code></li><li><code>Color.BLUE</code></li><li><code>Color.CYAN</code></li><li><code>Color.GREEN</code></li><li><code>Color.ORANGE</code></li><li><code>Color.PURPLE</code></li><li><code>Color.RED</code></li><li><code>Color.TRANSPARENT</code></li><li><code>Color.WHITE</code></li><li><code>Color.YELLOW</code></li></ul> |

```python
# Print text in different colors
print("Default text color")
set_console_text_color(Color.RED)
print("Red text color")
```

![The VEXcode Console, showing the Console and blue-colored text saying "Default text color" displayed on the first line and red-colored "Red text color" on the second line.](/_static/img/console_examples/print_color.png)
