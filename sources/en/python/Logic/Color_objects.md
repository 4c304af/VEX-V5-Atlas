---
title: Custom Colors | VEX V5 - Python API
description: Explore the Python API reference for custom colors on VEX V5. Find detailed descriptions for methods, parameters, and examples for creating and using custom colors in color-based functions.
---


```{highlight} python
:linenothreshold: 5
```

# Custom Colors

```{contents}
:local: true
```

## Introduction

VEX V5 supports the use of custom colors for drawing, text, and LEDs. Custom colors can be created using RGB values, hex codes, HSV values, or predefined constants. Custom Colors includes methods for both creating and updating color objects. Below is a list of available methods:

**Constructors – Create a new <code>Color</code> object.**  
- [<code>Color(value)</code>](#creating-a-custom-color) – Accepts a predefined constant, hex string (e.g. <code>"#FFF700"</code>), or hex integer (e.g. <code>0xFFF700</code>).  
- [<code>Color(r, g, b)</code>](#rgb) – Creates a color using red, green, and blue values (0–255).  

**Mutators – Update an existing <code>Color</code> object.**  
- [<code>rgb</code>](#rgb) – Updates a color using new RGB values.  
- [<code>hsv</code>](#hsv) – Updates a color using hue (0–360), saturation, and brightness (0.0–1.0).  
- [<code>web</code>](#web) – Updates a color using a web hex color string (e.g. <code>"#32C8B6"</code>).  

## Creating a Custom Color

To use a custom color, you must first create a <code>Color</code> object using one of the following constructors:

### Hexadecimal Integer

Creates a color using a six-digit hexadecimal integer.

**Usage:**<br>
<code>Color(value)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>value</code>   | A six-digit integer in hexadecimal format (e.g., <code>0xFFF700</code> for yellow). |


```python
# Construct a yellow Color "yellow" using a
# hexadecimal value
yellow = Color(0xFFF700)

brain.screen.set_pen_color(yellow)
brain.screen.print("My Yellow")
```

### RGB

Creates a color using separate red, green, and blue values.

**Usage:**<br>
<code>Color(r, g, b)</code>

| Parameter |	Description |
|:---------:|:------------|
| <code>r</code> |	An integer from 0 to 255 representing the red component. |
| <code>g</code> |	An integer from 0 to 255 representing the green component. |
| <code>b</code> |	An integer from 0 to 255 representing the blue component. |

```python
# Construct a yellow Color "yellow" using
# RGB values
yellow = Color(255, 247, 0)

brain.screen.set_pen_color(yellow)
brain.screen.print("My Yellow")
```

### Web Color

Creates a color using a web color string (hex code).

**Usage:**<br>
<code>Color(value)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>value</code>   | A web color as a string (hex code) (e.g., <code>"#FFF700"</code>). |

```python
# Construct a yellow Color "yellow" using a
# web string
yellow = Color("#FFF700")

brain.screen.set_pen_color(yellow)
brain.screen.print("My Yellow")
```

### Predefined Color

Creates a color using a predefined <code>Color</code> constant.

**Usage:**<br>
<code>Color(value)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>value</code>   | A built-in color constant:<br><code>BLACK</code>, <code>BLUE</code>, <code>CYAN</code>, <code>GREEN</code>, <code>ORANGE</code>, <code>PURPLE</code>, <code>RED</code>, <code>TRANSPARENT</code>, <code>WHITE</code>, <code>YELLOW</code>. |

```python
# Construct a yellow Color "yellow" using a
# predefined Color constant
yellow = Color.YELLOW

brain.screen.set_pen_color(yellow)
brain.screen.print("My Yellow")
```

## Mutators

These methods update the color of an existing <code>Color</code> object. To use them, assign a <code>Color</code> to a variable when creating it, then call the method on that variable to change its color.

### rgb

<code>rgb</code> updates the color of an existing <code>Color</code> object using RGB values.

**Usage:**<br>
<code>variable_name.rgb(r, g, b)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>r</code> | An integer from 0 to 255 representing the red component of the color. |
| <code>g</code> | An integer from 0 to 255 representing the green component of the color. |
| <code>b</code> | An integer from 0 to 255 representing the blue component of the color. |

```python 
# Create a custom teal color and set it as the pen color
brain_color = Color(50, 200, 180)
brain.screen.set_pen_color(brain_color)

# Draw a rectangle with the teal outline
brain.screen.draw_rectangle(5, 10, 80, 40)

# Draw another rectangle with a magenta outline
brain_color.rgb(170, 40, 150)
brain.screen.set_pen_color(brain_color)
brain.screen.draw_rectangle(5, 60, 80, 40)
```

### hsv

<code>hsv</code> updates the color of an existing <code>Color</code> object using HSV values.

**Note:** <code>hsv</code> can only be used to change a <code>Color</code> object that has already been created. It cannot be used to create a new <code>Color</code> Object.

**Usage:**<br>
<code>variable_name.hsv(h, s, v)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>h</code> | An integer from 0 to 359 representing the hue of the color. |
| <code>s</code> | A float from 0.0 to 1.0 representing the saturation of the color. |
| <code>v</code> | A float from 0.0 to 1.0 representing the brightness of the color. |

```python 
# Create a custom teal color using RGB (HSV can't be used)
brain_color = Color(50, 200, 180)
brain.screen.set_pen_color(brain_color)

# Draw a rectangle with the teal outline
brain.screen.draw_rectangle(5, 10, 80, 40)

# Draw another rectangle with a magenta outline
brain_color.hsv(300, 0.75, 0.78)
brain.screen.set_pen_color(brain_color)
brain.screen.draw_rectangle(5, 60, 80, 40)
```

### web

<code>web</code> updates the color of an existing <code>Color</code> object using a web color (hex code).

**Usage:**<br>
<code>variable_name.web(value)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>value</code> | A web color as a string (hex code) (e.g., <code>"#FFF700"</code>). |

```python
# Create a custom teal color and set it as the pen color
brain_color = Color("#32C8B6")
brain.screen.set_pen_color(brain_color)

# Draw a rectangle with the teal outline
brain.screen.draw_rectangle(5, 10, 80, 40)

# Draw another rectangle with the new magenta outline
brain_color.web("#AA2896")
brain.screen.set_pen_color(brain_color)
brain.screen.draw_rectangle(5, 60, 80, 40)
```