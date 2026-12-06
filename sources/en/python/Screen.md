---
title: Screen | VEX V5 - Python API
description: Explore the Python API reference for the Screen with V5 Brain. Find detailed descriptions for methods, parameters, and usage examples to print or draw on the screen.
---

```{highlight} python
:linenothreshold: 5
```

# Screen

```{contents}
:local: true
```


## Introduction

The Screen methods control how the V5 Brain shows text, numbers, and graphics on its touchscreen, and how it responds to touch input.

By default, the font for printing to the Brain is **monospaced small** which has 12 rows and 48 columns.

For drawing, the Brain's resolution is 480 x 240 pixels.

![The V5 Brain screen with red grid lines showing the layout of 12 rows and 48 columns in total. The pixel dimensions are 479 wide by 239 tall. The upper left corner begins at (0,0) pixels and row 1, column 1, while the lower right corner ends at (479, 239) pixels and row 12, column 48.](/_static/img/screen/brain-resolution.png)

Below is a list of all methods:

**Cursor Print — Place and print text.**
- [<code>print</code>](#print) — Prints text, numbers, or variable values at the current cursor position.
- [<code>set_cursor</code>](#set-cursor) — Moves the cursor to a specific row and column.
- [<code>next_row</code>](#next-row) — Moves the cursor to column 1 of the next row.
- [<code>clear_row</code>](#clear-row) — Clears a row of text.
- [<code>row</code>](#row) — Returns the row where text will be printed.
- [<code>column</code>](#column) — Returns the column where text will be printed.
- [<code>print_at</code>](#print-at) — Prints text, numbers, or variable values at a specific x and y coordinate.
- [<code>get_string_width</code>](#get-string-width) — Returns the width of a string in pixels using the current font.
- [<code>get_string_height</code>](#get-string-height) — Returns the height of a string in pixels using the current font.
- [<code>clear_line</code>](#clear-line) — Clears a line of text.
- [<code>new_line</code>](#new-line) — Moves the cursor to a new line.

**Mutators — Change screen settings, colors, and drawing behavior.**
- [<code>clear_screen</code>](#clear-screen) — Clears the screen of all drawings and text.
- [<code>set_font</code>](#set-font) — Sets the font for printed text.
- [<code>set_pen_width</code>](#set-pen-width) — Sets the thickness of drawn lines and shape outlines.
- [<code>set_pen_color</code>](#set-pen-color) — Sets the color of text, pixels, lines, and shape outlines.
- [<code>set_fill_color</code>](#set-fill-color) — Sets the fill color for drawn shapes and printed text backgrounds.
- [<code>set_origin</code>](#set-origin) — Sets the origin used for coordinate-based printing and drawing.

**Draw — Add graphics to the screen.**
- [<code>draw_pixel</code>](#draw-pixel) — Draws one pixel at a coordinate.
- [<code>draw_line</code>](#draw-line) — Draws a line between two points.
- [<code>draw_rectangle</code>](#draw-rectangle) — Draws a rectangle.
- [<code>draw_circle</code>](#draw-circle) — Draws a circle.
- [<code>render</code>](#render) — Updates the Brain's screen with text and drawings only when called.
- [<code>set_clip_region</code>](#set-clip-region) — Restricts where drawings and text can appear.

**Getters — Check touch state and touch position.**
- [<code>pressing</code>](#pressing) — Returns whether the screen is being pressed.
- [<code>x_position</code>](#x-position) — Returns the x-coordinate of the last screen press.
- [<code>y_position</code>](#y-position) — Returns the y-coordinate of the last screen press.

**Callbacks — Respond to touch events on the screen.**
- [<code>pressed</code>](#pressed) — Registers a function to be called when the screen is pressed.
- [<code>released</code>](#released) — Registers a function to be called when the screen is released.

For information on constructing a Brain to gain access to the <code>screen</code> methods, see [Brain](Brain.md).

## Cursor Print

### print

```{vexcode_new}
id: v5_looks_brain_screen_print
```

<code>print</code> prints text, numbers, or variable values on the Brain screen at the current cursor position and font.

**Usage:**

<code>brain.screen.print(text, sep, precision)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>text</code> | The text, number, or variable value to print. |
| <code>sep</code> | Optional. A string to insert between values. This must be written as a keyword argument (sep=). The default is <code>""</code>.|
| <code>precision</code> | Optional. The number of decimal places to display when printing simple numbers. This must be written as a keyword argument(<code>precision=</code>). The default is 2.|

```python
# Print on the Brain's screen
brain.screen.print("Hello, Robot!")
```

![A screenshot of the V5 Brain showing "Hello Robot" printed on the screen in the upper left corner in white text.](/_static/img/screen/print-on-screen.png)

<!-- ```python
# Print the numbers 1, 2, 3 and 4 on the Brain's screen at
# current cursor position separated by a '-'.
brain.screen.print(1, 2, 3, 4, sep='-')
``` -->

### set_cursor

```{vexcode_new}
id: v5_looks_brain_screen_set_cursor
```

<code>set_cursor</code> moves the cursor to a specific row and column on the Brain screen. The next [<code>print</code>](#print) call will start printing at that location. How many rows and columns can comfortably fit depends on the selected font. With the default monospaced medium font, up to 8 rows and 13 columns can be displayed clearly. Text placed beyond this range may be cut off or become difficult to read.

Monospaced fonts have characters that are all the same width, making text placement consistent. In contrast, proportional fonts vary in character width, so some letters take up more space than others. However, regardless of which type is used, <code>set_cursor</code> positions the cursor based on row and column size, not font style. The font size can be adjusted using the [<code>set_font</code>](#set-font).

**Usage:**

<code>brain.screen.set_cursor(row, column)</code>

| Parameters | Description |
| :----------------:|:-------------------------------------- |
| <code>row</code> | The row to move the cursor to. |
| <code>column</code> | The column to move the cursor to. |

```python
# Display text starting at Row 3 Column 12
brain.screen.set_cursor(3, 12)
brain.screen.print("Row 3, Column 12")
```

![A screenshot of the V5 Brain showing Row 3 Column 12 printed in the upper portion near the center of screen, at that position.](/_static/img/screen/set-cursor.png)

### next_row

```{vexcode_new}
id: v5_looks_brain_screen_new_line
```

<code>next_row</code> moves the cursor to the next row.

**Usage:**

<code>brain.screen.next_row()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

```python
# Print two lines of text on the Brain's screen
brain.screen.print("Line 1")
brain.screen.next_row()
brain.screen.print("Line 2")
```

![A screenshot of the V5 Brain screen showing two lines of white text in the upper left corner. The top line reads Line 1, and the second line directly below it reads Line 2.](/_static/img/screen/next-row.png)

### clear_row

```{vexcode_new}
id: v5_looks_brain_screen_clear_line
```

<code>clear_row</code> clears a single row of text on the Brain screen.

**Usage:**

<code>brain.screen.clear_row(row, color)</code>

| Parameters | Description |
| :----------------:| :-------------------------------------- |
| <code>row</code> | Optional. The row to clear. The default is the current cursor row. |
| <code>color</code> | Optional. A valid [color](Logic/Color_objects.md), a hex value, or a web string. |

```python
# Only keep the text on row 1
brain.screen.print("This text stays")
brain.screen.next_row
brain.screen.print("This text disappears")
wait(3, SECONDS)

brain.screen.clear_row()
```

### row

```{vexcode_new}
id: v5_sensing_brain_screen_row
```

<code>row</code> returns the row where text will be printed as an integer.

**Usage:**

<code>brain.screen.row()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

```python
# Display the cursor's current row
brain.screen.set_cursor(3, 2)
brain.screen.print(brain.screen.row())
```

![A screenshot of the V5 Brain screen showing the text 3 in white in the upper left quadrant of the screen, at the row 3 column 2 position.](/_static/img/screen/row.png)


### column

```{vexcode_new}
id: v5_sensing_brain_screen_column
```

<code>column</code> returns the column where text will be printed as an integer.

**Usage:**

<code>brain.screen.column()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

```python
# Display the cursor's current column
brain.screen.set_cursor(3, 15)
brain.screen.print(brain.screen.column())
```

![A screenshot of the V5 Brain screen showing the text 15 in white in the upper left quadrant of the screen, at the row 3 column 15 position.](/_static/img/screen/column.png)

### print_at

```{vexcode_new}
id: v5_looks_brain_screen_print_at
```

<code>print_at</code> prints text, numbers, or variable values on the Brain screen at specific x and y coordinates with the current [font](#set-font) and [origin](#set-origin).

**Usage:**

<code>brain.screen.print_at(text, x, y, sep, precision, opaque)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>text</code> | The text, number, or variable value to print. |
| <code>x</code> | The x-coordinate to print at as a keyword argument (<code>x=</code>), referenced to the screen origin. |
| <code>y</code> | The y-coordinate to print at as a keyword argument (<code>y=</code>), referenced to the screen origin. |
| <code>sep</code> | Optional. A string to insert between values. This must be written as a keyword argument (sep=). The default is <code>" "</code>. |
| <code>precision</code> | Optional. The number of decimal places to display when printing simple numbers. This must be written as a keyword argument(<code>precision=</code>). The default is 2. |
| <code>opaque</code> | Optional. A Boolean value indicating whether or not the text should clear background pixels. The default is <code>True</code>. |

```python
# Display text at the center of the screen
brain.screen.print_at("Center", x=220, y=120)
```

![A screenshot of the V5 Brain screen with white text reading Center in the center of the screen.](/_static/img/screen/print-at.png)

### get_string_width

<code>get_string_width</code> returns the width of a string in pixels as an integer, using the current [font](#set-font).

**Usage:**<br>
<code>brain.screen.get_string_width(string)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>string</code>             | The string to measure.                  |


### get_string_height

<code>get_string_height</code> returns the height of a string in pixels as an integer, using the current [font](#set-font).

**Usage:**<br>
<code>brain.screen.get_string_height(string)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>string</code> | The string to measure. |

### clear_line

<code>clear_line</code> clears the current row of text.

**Usage:**
<code>brain.screen.clear_line()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |


### new_line

<code>new_line</code> moves the cursor to column 1 on the next row on the Brain screen.

**Usage:**

<code>brain.screen.new_line()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

## Mutators

### clear_screen

```{vexcode_new}
id: v5_looks_brain_screen_clear_screen
```

<code>clear_screen</code> clears all drawings and text from the Brain screen.

**Usage:**

<code>brain.screen.clear_screen(color)</code>

| Parameters | Description |
| :----------------:| :-------------------------------------- |
| <code>color</code> | Optional. A valid color option: <ul><li><code>Color.RED</code> </li><li><code>Color.GREEN</code></li><li><code>Color.BLUE</code></li><li><code>Color.YELLOW</code></li><li><code>Color.ORANGE</code></li><li><code>Color.PURPLE</code></li><li><code>Color.CYAN</code></li><li><code>Color.BLACK</code> (Default)</li><li><code>Color.WHITE</code></li></ul> |


```python
# Print VEXcode on the screen
brain.screen.print("VEXcode")
wait(2, SECONDS)
# Clear screen to black
brain.screen.clear_screen()
```

```python
# Print VEXcode on the screen
brain.screen.print("VEXcode")

# Clear screen to blue using predefined color
brain.screen.clear_screen(Color.BLUE)
```

![A screenshot of the V5 Brain screen with the entire printable area in bright blue.](/_static/img/screen/clear-screen-color.png)

### set_font

```{vexcode_new}
id: v5_looks_brain_screen_set_font
```

<code>set_font</code> sets the font used for displaying text on the Brain screen. This font will apply to all text printed after this method runs.

**Usage:**

<code>brain.screen.set_font(font)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>font</code> | A valid font option below.  |
 |

| ![A screenshot of the V5 Brain screen with numbers and letters printed in white in the upper left corner in MONO 12 font. It shows A-Z on one line, across about a quarter of the width of screen. In the bottom left corner it reads 80 columns and 20 rows.](/_static/img/fonts/mono-12.png)<br><code>FontType.MONO12</code> | ![The same image as the one previous, with Mono 15 font. It shows A-Z on one line, across nearly half width of the screen. In the bottom left corner it reads 68 columns and 16 rows.](/_static/img/fonts/mono15.png)<br><code>FontType.MONO15</code>  | ![The same image as the one previous, with Mono 20 font. It shows A-Z on one line, across nearly two thirds of the width of the screen. In the bottom left corner it reads 48 columns and 12 rows.](/_static/img/fonts/mono20.png)<br><code>FontType.MONO20</code> |
|:--:|:--:|:--:|
| ![The same image as the one previous, with Mono 30 font. It shows A-Z on one line, across nearly the whole width of the screen. In the bottom left corner it reads 32 columns and 8 rows.](/_static/img/fonts/mono30.png)<br><code>FontType.MONO30</code> | ![The same image as the one previous, with Mono 40 font. It shows A-X on one line, spanning the width the screen. In the bottom left corner it reads 24 columns and 6 rows.](/_static/img/fonts/mono40.png)<br><code>FontType.MONO40</code>  | ![The same image as the one previous, with Mono 60 font. It shows A-P on one line, spanning the width the screen. On the bottom it reads 16 columns and 4 rows.](/_static/img/fonts/mono60.png)<br><code>FontType.MONO60</code>  |
 ![The same image as the one previous, with Prop 20 font. It shows A-Z on one line, across nearly two thirds of the width of the screen. In the bottom left corner it reads 48 columns and 12 rows.](/_static/img/fonts/prop20.png)<br><code>FontType.PROP20</code>  | ![The same image as the one previous, with Prop 30 font. It shows A-Z on one line, spanning nearly the width of the screen. In the bottom left corner it reads 32 columns and 8 rows.](/_static/img/fonts/prop30.png)<br><code>FontType.PROP30</code> | ![The same image as the one previous, with Prop 40 font. It shows A-U on one line, spanning the width of the screen. In the bottom left corner it reads 24 columns and 6 rows.](/_static/img/fonts/prop40.png)<br><code>FontType.PROP40</code> |
| ![The same image as the one previous, with Prop 60 font. It shows A-N on one line, spanning the width of the screen. On the bottom it reads 15 columns and 4 rows.](/_static/img/fonts/prop60.png)<br><code>FontType.PROP60</code> | |  ||

```python
# Set the font type to MONO40
brain.screen.set_font(FontType.MONO40)
brain.screen.print("VEX")
```

![A screenshot of the V5 Brain screen reads VEX in white in the upper left corner, in larger font than the default.](/_static/img/screen/set-font.png)

### set_pen_width

```{vexcode_new}
id: v5_looks_brain_screen_set_pen_width
```

<code>set_pen_width</code> sets the thickness of drawn lines and shape outlines.

**Usage:**

<code>brain.screen.set_pen_width(value)</code>

| Parameters | Description |
| :----------------:| :-------------------------------------- |
| <code>value</code> | The pen width, in pixels, from 0 to 32. |


```python
# Draw a rectangle with a pen width of 10
brain.screen.set_pen_width(10)
brain.screen.draw_rectangle(50, 50, 130, 60)
```

![A screenshot of the V5 Brain screen showing a rectangle with thick borders printed in the upper left quadrant of the screen.](/_static/img/screen/set-pen-width.png)

### set_pen_color

```{vexcode_new}
id: v5_looks_brain_screen_set_pen_color
```

<code>set_pen_color</code> sets the color of text, pixels, lines, and shape outlines.

**Usage:**

<code>brain.screen.set_pen_color(color)</code>

| Parameters | Description |
| :----------------:| :-------------------------------------- |
| <code>color</code> | The pen and font color to use. Options include: <ul><li><code>Color.RED</code> </li><li><code>Color.GREEN</code></li><li><code>Color.BLUE</code></li><li><code>Color.YELLOW</code></li><li><code>Color.ORANGE</code></li><li><code>Color.PURPLE</code></li><li><code>Color.CYAN</code></li><li><code>Color.TRANSPARENT</code></li><li><code>Color.WHITE</code></li></ul> You can also specify a [custom color](Logic/Color_objects.md). |

```python
# Draw a rectangle with orange borders
brain.screen.set_pen_color(Color.ORANGE)
brain.screen.draw_rectangle(50, 50, 130, 60)
```

![A screenshot of the V5 Brain screen showing a rectangle drawn in orange in the upper left quadrant of the screen.](/_static/img/screen/set-pen-color.png)

<!-- ```python
# Set pen color red using a hex value
brain.screen.set_pen_color(0xFF0000)

# Set pen color blue using predefined color
brain.screen.set_pen_color(Color.BLUE)

# Set pen color green using web string
brain.screen.set_pen_color("#00FF00")
``` -->

### set_fill_color

```{vexcode_new}
id: v5_looks_brain_screen_set_fill_color
```

<code>set_fill_color</code> sets the fill color used when shapes are drawn.

**Usage:**

<code>brain.screen.set_fill_color(color)</code>

| Parameters | Description |
| :----------------:| :-------------------------------------- |
| <code>color</code> | The fill color to use. Options include: <ul><li><code>Color.RED</code> </li><li><code>Color.GREEN</code></li><li><code>Color.BLUE</code></li><li><code>Color.YELLOW</code></li><li><code>Color.ORANGE</code></li><li><code>Color.PURPLE</code></li><li><code>Color.CYAN</code></li><li><code>Color.TRANSPARENT</code></li><li><code>Color.WHITE</code></li></ul> You can also specify a [custom color](Logic/Color_objects.md). |

```python
# Draw a purple rectangle
brain.screen.set_fill_color(Color.PURPLE)
brain.screen.draw_rectangle(50, 130, 100, 60)
```

![A screenshot of the V5 Brain screen showing a rectangle filled with purple in the lower left quadrant of the screen.](/_static/img/screen/set-fill-color.png)

<!-- ```python
# Set pen color red using a hex value
brain.screen.set_fill_color(0xFF0000)

# Set pen color blue using predefined color
brain.screen.set_fill_color(Color.BLUE)

# Set pen color green using web string
brain.screen.set_fill_color("#00FF00")
``` -->

### set_origin

```{vexcode_new}
id: v5_looks_brain_screen_set_origin
```

<code>set_origin</code> sets the origin used for drawing and coordinate-based printing on the Brain screen. By default, the origin is the top-left corner of the screen.

**Usage:**

<code>brain.screen.set_origin(x, y)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>x</code> | The x-coordinate to set as the origin, from 0 to 479. |
| <code>y</code> | The y-coordinate to set as the origin, from 0 to 239. |


## Draw

### draw_pixel

```{vexcode_new}
id: v5_looks_brain_screen_draw_pixel
```

<code>draw_pixel</code> draws one pixel at the selected x and y coordinate using the current pen color.

**Usage:**

<code>brain.screen.draw_pixel(x, y)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>x</code> | The x-coordinate to draw the pixel, from 0 to 479, referenced to the screen origin. |
| <code>y</code> | The y-coordinate to draw the pixel, from 0 to 239, referenced to the screen origin. |

```python
# Draw the pixels marking the corners of a square
brain.screen.draw_pixel(250, 100)
brain.screen.draw_pixel(275, 100)
brain.screen.draw_pixel(250, 125)
brain.screen.draw_pixel(275, 125)
```

![A screenshot of the V5 Brain screen showing an assortment of pixels showing the corners of a square near the center of the screen.](/_static/img/screen/draw-pixel.png)

### draw_line

```{vexcode_new}
id: v5_looks_brain_screen_draw_line
```

<code>draw_line</code> draws a line from the first screen coordinate to the second screen coordinate using the current pen width and pen color.

**Usage:**

<code>brain.screen.draw_line(start_x, start_y, end_x, end_y)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>start_x</code> | The x-coordinate in pixels of the start of the line, from 0 to 479, referenced to the screen origin. |
| <code>start_y</code> | The y-coordinate in pixels of the start of the line, from 0 to 239, referenced to the screen origin. |
| <code>end_x</code> | The x-coordinate in pixels of the end of the line, from 0 to 479, referenced to the screen origin. |
| <code>end_y</code> | The y-coordinate in pixels of the end of the line, from 0 to 239, referenced to the screen origin. |


```python
# Draw a line from the top left to bottom right of the screen
brain.screen.draw_line(0, 0, 479, 239)
```

![A screenshot of the V5 Brain screen shows a thin diagonal line across the center, from the upper left corner to the lower right corner.](/_static/img/screen/draw-line.png)

### draw_rectangle

```{vexcode_new}
id: v5_looks_brain_screen_draw_rectangle
```

<code>draw_rectangle</code> draws a rectangle using the current pen width, pen color, and fill color, unless the optional <code>color</code> parameter is used.

**Usage:**

<code>brain.screen.draw_rectangle(x, y, width, height, color)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>x</code> |  The x-coordinate in pixels of the top-left corner of the rectangle from 0 to 479. |
| <code>y</code> | The y-coordinate in pixels of the top-left corner of the rectangle from 0 to 239. |
| <code>width</code> | The width of the rectangle. |
| <code>height</code> | The height of the rectangle. |
| <code>color</code> | Optional. A valid color option: <ul><li><code>Color.RED</code> </li><li><code>Color.GREEN</code></li><li><code>Color.BLUE</code></li><li><code>Color.YELLOW</code></li><li><code>Color.ORANGE</code></li><li><code>Color.PURPLE</code></li><li><code>Color.CYAN</code></li><li><code>Color.TRANSPARENT</code></li><li><code>Color.WHITE</code></li></ul> You can also specify a [custom color](Logic/Color_objects.md). |

```python
# Draw a rectangle on the screen
brain.screen.draw_rectangle(50, 50, 130, 60)
```

![A screenshot of the V5 Brain's screen shows a rectangle with a thin white border printed in the upper left quadrant.](/_static/img/screen/draw-rectangle.png)

<!-- ```python
# Draw a green rectangle that is filled using red
brain.screen.set_pen_color(Color.GREEN)
brain.screen.draw_rectangle(50, 50, 20, 20, Color.RED)
``` -->

### draw_circle

```{vexcode_new}
id: v5_looks_brain_screen_draw_circle
```

<code>draw_circle</code> draws a circle using the current pen width, pen color, and fill color, unless the optional <code>color</code> parameter is used.

**Usage:**

<code>brain.screen.draw_circle(x, y, radius, color)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>x</code> | The x-coordinate in pixels of the center of the circle, from 0 to 479, referenced to the screen origin. |
| <code>y</code> | The y-coordinate in pixels of the center of the circle, from 0 to 239, referenced to the screen origin. |
| <code>radius</code> | The radius of the circle, in pixels. |
| <code>color</code> | Optional. The fill color to use. Options include: <ul><li><code>Color.RED</code> </li><li><code>Color.GREEN</code></li><li><code>Color.BLUE</code></li><li><code>Color.YELLOW</code></li><li><code>Color.ORANGE</code></li><li><code>Color.PURPLE</code></li><li><code>Color.CYAN</code></li><li><code>Color.TRANSPARENT</code></li><li><code>Color.WHITE</code></li></ul> You can also specify a [custom color](Logic/Color_objects.md). |

```python
# Draw a circle on the screen
brain.screen.draw_circle(120, 120, 40)
```

![A screenshot of the V5 Brain screen shows a circle with a thin white border drawn in the center.](/_static/img/screen/draw-circle.png)


<!-- ```python
# Draw a green circle that is filled using blue
brain.screen.set_pen_color(Color.GREEN)
brain.screen.set_fill_color(Color.BLUE)
brain.screen.draw_circle(50, 50, 10)
```

```python
# Draw a green circle that is filled using red
brain.screen.set_pen_color(Color.GREEN)
brain.screen.draw_circle(100, 50, 10, Color.RED)
``` -->

### render

<code>render</code> enables double buffering for the Brain's screen. Once called, any drawing commands (like text, shapes, or images) will no longer appear immediately for the rest of the project. Instead, updates will only be shown when <code>render</code> is used again. This allows for smoother and more controlled screen updates, but means nothing will be visible until <code>render</code> is used.

**Usage:**

<code>brain.screen.render()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

```python
# Render text after moving
brain.screen.render()
brain.screen.print("Render later...")
drivetrain.drive_for(FORWARD, 100, MM)
drivetrain.turn_for(RIGHT, 90, DEGREES)
brain.screen.render()
```

### set_clip_region

<code>set_clip_region</code> defines a rectangular area on the screen where all drawings and text will be confined. Any content outside this region will not be displayed.

**Usage:**

<code>brain.screen.set_clip_region(x, y, width, height)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>x</code> | The x position of the top-left corner of the rectangle, referenced to the screen origin. |
| <code>y</code> | The y position of the top-left corner of the rectangle, referenced to the screen origin. |
| <code>width</code> | The width of the rectangle. |
| <code>height</code> | The height of the rectangle. |

```python
# Restrict text and drawings to a specific region
brain.screen.set_clip_region(0, 0, 120, 120)
brain.screen.draw_rectangle(60, 60, 100, 100, Color.RED)
brain.screen.print_at("Cut off!", x=60, y=60)
```

![A screenshot of the V5 Brain screen with white text that read Cut of with a solid red square directly beneath it, in the upper left quadrant of the screen showing what prints within the clip region.](/_static/img/screen/set_clip_region.png)

## Touch

### pressing

```{vexcode_new}
id: v5_sensing_brain_screen_pressing
```

<code>pressing</code> returns a Boolean indicating whether the Brain screen is currently being pressed.

- <code>True</code> - The screen is being pressed.
- <code>False</code> - The screen is not being pressed.

**Usage:**

<code>brain.screen.pressing()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

```python
# Change the screen's color after it's pressed
while not brain.screen.pressing():
    wait(5, MSEC)
brain.screen.set_fill_color(Color.GREEN)
brain.screen.draw_rectangle(0, 0, 479, 239)
```

```python
# Display different messages after the screen is pressed
while not brain.screen.pressing():
    wait(5, MSEC)
brain.screen.print("First message!")
brain.screen.next_row()
# Lift finger to press the screen again
while brain.screen.pressing():
    wait(5, MSEC)
while not brain.screen.pressing():
    wait(5, MSEC)
brain.screen.print("Second message!")
brain.screen.next_row()
```

### x_position

```{vexcode_new}
id: v5_sensing_brain_screen_x_position
```

<code>x_position</code> returns the x-coordinate of the last screen press as an integer from 0 (left) to 479 (right).

**Usage:**

<code>brain.screen.x_position()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

```python
# Display a circle where the screen is pressed
while not brain.screen.pressing():
    wait(5, MSEC)
brain.screen.set_fill_color(Color.WHITE)
brain.screen.draw_circle(brain.screen.x_position(), brain.screen.y_position(), 20)
```

### y_position

```{vexcode_new}
id: v5_sensing_brain_screen_y_position
```

<code>y_position</code> returns the y-coordinate of the last screen press as an integer from 0 (top) to 239 (bottom).

**Usage:**

<code>brain.screen.y_position()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

```python
# Display a circle where the screen is pressed
while not brain.screen.pressing():
    wait(5, MSEC)
brain.screen.set_fill_color(Color.WHITE)
brain.screen.draw_circle(brain.screen.x_position(), brain.screen.y_position(), 20)
```

## Callbacks

### pressed

```{vexcode_new}
id: v5_events_brain_screen_pressed
```

<code>pressed</code> registers a function to be called when the Brain's Screen is pressed.

**Usage:**

<code>brain.screen.pressed(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](/home/python/Logic/Functions.md) that executes when the Brain screen is pressed. |
| <code>arg</code> | Optional. A [tuple](Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Using Functions with Parameters](/home/python/Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Screen pressed")

# Call my_function whenever the Brain screen is pressed
brain.screen.pressed(my_function)
```

### released

```{vexcode_new}
id: v5_events_brain_screen_released
```

<code>released</code> registers a function to be called when the screen is released (touch removed).

**Usage:**

<code>brain.screen.released(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](/home/python/Logic/Functions.md) that executes when the Brain screen is released. |
| <code>arg</code> | Optional. A [tuple](Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Using Functions with Parameters](/home/python/Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Screen released")

# Call my_function whenever the Brain screen is released
brain.screen.released(my_function)
```
