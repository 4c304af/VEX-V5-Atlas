---
title: Controller | VEX V5 - Python API
description: Explore the Python API reference for the VEX V5 Controller. Find detailed descriptions for functions, usage, and examples.
---

```{highlight} python
:linenothreshold: 5
```

# Controller

```{contents}
:local: true
```

## Introduction

The V5 Controller has buttons, two joysticks, a rumble motor, and a screen. Controller methods can be used to check button presses, read joystick movement, rumble the Controller, enable or disable configured Controller actions, run functions when Controller events happen, or display text on the Controller screen.

Configured Controller actions are controller behaviors set in the Devices menu. Use <code>remote_control_code_enabled</code> to temporarily enable or disable those configured actions during a project.

This page uses <code>controller_1</code> as the example Controller name. Replace it with your own configured name as needed.

Below is a list of all available methods:

**Actions — Rumble the Controller or enable/disable configured Controller actions.**
- [<code>rumble</code>](#rumble) — Plays a rumble pattern on the Controller.
- [<code>remote_control_code_enabled</code>](#remote_control_code_enabled) — Enables or disables Controller actions configured in the Devices menu.

**Screen — Display text and numbers on the Controller screen.**
- [<code>print</code>](#print) — Displays text, numbers, or variable values on the Controller screen.
- [<code>set_cursor</code>](#set_cursor) — Moves the cursor to a specified row and column on the Controller screen.
- [<code>column</code>](#column) — Returns the current cursor column on the Controller screen.
- [<code>row</code>](#row) — Returns the current cursor row on the Controller screen.
- [<code>clear_screen</code>](#clear_screen) — Clears the Controller screen.
- [<code>clear_row</code>](#clear_row) — Clears one row on the Controller screen.
- [<code>next_row</code>](#next_row) — Moves the cursor to the next row on the Controller screen.

**Getters — Read button states and joystick positions.**
- [<code>.pressing</code>](#pressing) — Returns whether a specified button is being pressed.
- [<code>.position</code>](#position) — Returns the position of a specified joystick axis.

**Callbacks — Run functions when Controller input changes.**
- [<code>.pressed</code>](#pressed) — Runs a function when a specified button is pressed.
- [<code>.released</code>](#released) — Runs a function when a specified button is released.
- [<code>.changed</code>](#changed) — Runs a function when the joystick's position changes along a specified axis.

**Constructor — Manually create a Controller object.**
- [<code>Controller</code>](#controller-1) — Creates a Controller object.

## Actions

### rumble

```{vexcode_new}
id: v5_controller_rumble
```

<code>rumble</code> plays a rumble pattern on the Controller. In the pattern string, periods are short rumbles, hyphens are long rumbles, and spaces are pauses.

**Usage:**<br>
<code>controller_1.rumble(pattern)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>pattern</code> | A string made of periods, hyphens, and spaces that represent the rumble pattern. |

```python
# Rumble the Controller with a short-short-long-long pattern
controller_1.rumble("..--")
```

### remote_control_code_enabled

```{vexcode_new}
id: v5_controller_remote_control_code_enabled
```

<code>remote_control_code_enabled</code> is a variable that enables or disables Controller actions configured in the Devices menu. Controller configured actions are enabled by default.

**Usage:**<br>
<code>remote_control_code_enabled = state</code>

| Value | Description |
| :---: | :---------- |
| <code>True</code> | Enables Controller configured actions. |
| <code>False</code> | Disables Controller configured actions. |

```python
# Drive forward or backward using the left joystick
remote_control_code_enabled = False

while True:
    if controller_1.axis3.position() > 0:
        drivetrain.drive(FORWARD)
    elif controller_1.axis3.position() < 0:
        drivetrain.drive(REVERSE)
    # Press A to use Controller configured actions again
    elif controller_1.buttonA.pressing():
        break
    else:
        drivetrain.stop()

    wait(20, MSEC)

remote_control_code_enabled = True
```

## Screen

The V5 Controller screen has 3 rows and 19 columns for displaying text and numbers.

![A screenshot of the V5 Controller screen, showing the rows and columns in the printable area. Row 1 Column 1 starts at the upper left corner and row 3, column 19 are in the lower right corner.](/_static/img/screen/controller-resolution.png)

### print

```{vexcode_new}
id: v5_controller_screen_print
```

<code>controller_1.screen.print</code> displays text, numbers, or variable values on the Controller screen using the current cursor position.

**Usage:**<br>
<code>controller_1.screen.print(value, sep, precision)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>value</code> | The text, number, or variable value to display on the Controller screen. More than one value can be printed by separating values with commas. |
| <code>sep</code> | Optional. A string to place between values. This must be written as a keyword argument, such as <code>sep="- "</code>. The default is <code>" "</code>. |
| <code>precision</code> | Optional. The number of decimal places to display when printing simple numbers. This must be written as a keyword argument, such as <code>precision=2</code>. The default is <code>2</code>. |

```python
# Print a number on the Controller screen
controller_1.screen.print(1)
```

```python
# Print multiple numbers separated by hyphens
controller_1.screen.print(1, 2, 3, 4, sep="-")
```

```python
# Print a number using one decimal place
controller_1.screen.print(1 / 3, precision=1)
```

### set_cursor

```{vexcode_new}
id: v5_controller_screen_set_cursor
```

<code>set_cursor</code> moves the cursor to a specified row and column on the Controller screen. The next printed value will appear at that position.

**Usage:**<br>
<code>controller_1.screen.set_cursor(row, col)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>row</code> | The row of the cursor, from <code>1</code> to <code>3</code>. |
| <code>col</code> | The column of the cursor, from <code>1</code> to <code>19</code>. |

```python
# Print text at row 2, column 1
controller_1.screen.set_cursor(2, 1)
controller_1.screen.print("Ready")
```

### column

<code>column</code> returns the current column where text will be printed on the Controller screen.

**Usage:**<br>
<code>controller_1.screen.column()</code>

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Print the current column number
controller_1.screen.set_cursor(2, 3)
controller_1.screen.print(controller_1.screen.column())
```

### row

<code>row</code> returns the current row where text will be printed on the Controller screen.

**Usage:**<br>
<code>controller_1.screen.row()</code>

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Print the current row number
controller_1.screen.set_cursor(2, 3)
controller_1.screen.print(controller_1.screen.row())
```

### clear_screen

```{vexcode_new}
id: v5_controller_screen_clear_screen
```

<code>clear_screen</code> clears the Controller screen and moves the cursor back to the starting position.

**Usage:**<br>
<code>controller_1.screen.clear_screen()</code>

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Print text, then clear the Controller screen
controller_1.screen.print("VEX V5")
wait(2, SECONDS)
controller_1.screen.clear_screen()
```

### clear_row

```{vexcode_new}
id: v5_controller_screen_clear_row
```

<code>clear_row</code> clears one row on the Controller screen.

**Usage:**<br>
<code>controller_1.screen.clear_row(row)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>row</code> | Optional. The row to clear, from <code>1</code> to <code>3</code>. If no row is provided, the current cursor row is cleared. |

```python
# Clear row 2 on the Controller screen
controller_1.screen.clear_row(2)
```

### next_row

```{vexcode_new}
id: v5_controller_screen_next_row
```

<code>next_row</code> moves the cursor to column 1 on the next row of the Controller screen. The next printed value will appear on that row.

**Usage:**<br>
<code>controller_1.screen.next_row()</code>

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Print on two rows
controller_1.screen.print("VEX V5")
controller_1.screen.next_row()
controller_1.screen.print("Controller")
```

## Getters

### .pressing

```{vexcode_new}
id: v5_controller_button_up_pressing
```

<code>.pressing</code> returns whether a specific button on the Controller is currently being pressed. This method must be called on a specific button object, such as <code>controller_1.buttonA</code>.

- <code>True</code> — The specified button is being pressed.
- <code>False</code> — The specified button is not being pressed.

**Usage:**<br>
One of the available button objects can be used with this method:

![The front and back side of the V5 Controller with the buttons highlighted in yellow. On the surface of the controller are up, down, left, and right arrow buttons on the left, and X, A, B, Y buttons clockwise from 12 o'clock on the right. On the back side of the controller are L1, L2, R1, and R2 on the left and right sides respectively.](/_static/img/controller/v5-controller-buttons-sticks-callout.png)

| Button | Command |
| :----: | :------ |
| <code>buttonA</code> | <code>controller_1.buttonA.pressing()</code> — The **A** button |
| <code>buttonB</code> | <code>controller_1.buttonB.pressing()</code> — The **B** button |
| <code>buttonX</code> | <code>controller_1.buttonX.pressing()</code> — The **X** button |
| <code>buttonY</code> | <code>controller_1.buttonY.pressing()</code> — The **Y** button |
| <code>buttonDown</code> | <code>controller_1.buttonDown.pressing()</code> — The **Down** button |
| <code>buttonUp</code> | <code>controller_1.buttonUp.pressing()</code> — The **Up** button |
| <code>buttonLeft</code> | <code>controller_1.buttonLeft.pressing()</code> — The **Left** button |
| <code>buttonRight</code> | <code>controller_1.buttonRight.pressing()</code> — The **Right** button |
| <code>buttonL1</code> | <code>controller_1.buttonL1.pressing()</code> — The **L1** button |
| <code>buttonL2</code> | <code>controller_1.buttonL2.pressing()</code> — The **L2** button |
| <code>buttonR1</code> | <code>controller_1.buttonR1.pressing()</code> — The **R1** button |
| <code>buttonR2</code> | <code>controller_1.buttonR2.pressing()</code> — The **R2** button |

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Turn right while L1 is pressed
while True:
    if controller_1.buttonL1.pressing():
        drivetrain.turn(RIGHT)
    else:
        drivetrain.stop()

    wait(20, MSEC)
```

### .position

```{vexcode_new}
id: v5_controller_axis1_position
```

<code>.position</code> returns the position of a joystick axis as a number from <code>-100</code> to <code>100</code>.

This method must be called on a specific axis object, such as <code>controller_1.axis1</code>.

**Usage:**<br>
One of the available axis objects can be used with this method:

![A VEX V5 Controller with the axes around the joysticks labeled. Axis 1 and 2 are around the right joystick, and Axis 3 and 4 are around the left.](/_static/img/controller/v5-controller-stick-axis-new-highlight.png)

| Axis | Command |
| :--: | :------ |
| <code>axis1</code> | <code>controller_1.axis1.position()</code> — The right joystick's horizontal axis |
| <code>axis2</code> | <code>controller_1.axis2.position()</code> — The right joystick's vertical axis |
| <code>axis3</code> | <code>controller_1.axis3.position()</code> — The left joystick's vertical axis |
| <code>axis4</code> | <code>controller_1.axis4.position()</code> — The left joystick's horizontal axis |

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Turn with the left joystick
remote_control_code_enabled = False

while True:
    if controller_1.axis4.position() > 10:
        drivetrain.turn(RIGHT)
    elif controller_1.axis4.position() < -10:
        drivetrain.turn(LEFT)
    else:
        drivetrain.stop()

    wait(20, MSEC)
```

## Callbacks

### .pressed

```{vexcode_new}
id: v5_events_controller_button_pressed
```

<code>.pressed</code> runs a function when the specified button is pressed. Once it is used, the function will run automatically each time that button is pressed.

**Usage:**<br>
One of the available button objects can be used with this method:

![The front and back side of the V5 Controller with the buttons highlighted in yellow. On the surface of the controller are up, down, left, and right arrow buttons on the left, and X, A, B, Y buttons clockwise from 12 o'clock on the right. On the back side of the controller are L1, L2, R1, and R2 on the left and right sides respectively.](/_static/img/controller/v5-controller-buttons-sticks-callout.png)

| Button | Command |
| :----: | :------ |
| <code>buttonA</code> | <code>controller_1.buttonA.pressed(callback, arg)</code> — The **A** button |
| <code>buttonB</code> | <code>controller_1.buttonB.pressed(callback, arg)</code> — The **B** button |
| <code>buttonX</code> | <code>controller_1.buttonX.pressed(callback, arg)</code> — The **X** button |
| <code>buttonY</code> | <code>controller_1.buttonY.pressed(callback, arg)</code> — The **Y** button |
| <code>buttonDown</code> | <code>controller_1.buttonDown.pressed(callback, arg)</code> — The **Down** button |
| <code>buttonUp</code> | <code>controller_1.buttonUp.pressed(callback, arg)</code> — The **Up** button |
| <code>buttonLeft</code> | <code>controller_1.buttonLeft.pressed(callback, arg)</code> — The **Left** button |
| <code>buttonRight</code> | <code>controller_1.buttonRight.pressed(callback, arg)</code> — The **Right** button |
| <code>buttonL1</code> | <code>controller_1.buttonL1.pressed(callback, arg)</code> — The **L1** button |
| <code>buttonL2</code> | <code>controller_1.buttonL2.pressed(callback, arg)</code> — The **L2** button |
| <code>buttonR1</code> | <code>controller_1.buttonR1.pressed(callback, arg)</code> — The **R1** button |
| <code>buttonR2</code> | <code>controller_1.buttonR2.pressed(callback, arg)</code> — The **R2** button |

| Parameter | Description |
| :-------: | :---------- |
| <code>callback</code> | A previously defined [function](Logic/Functions.md) to run each time the specified button is pressed. |
| <code>arg</code> | Optional. A tuple containing arguments to pass to the callback function. See [Using Events with Parameters](Logic/Events.md#using-events-with-parameters) for more information. |

```python
# Drive forward when A is pressed
def drive_forward():
    drivetrain.drive_for(FORWARD, 100, MM)

controller_1.buttonA.pressed(drive_forward)
```

### .released

```{vexcode_new}
id: v5_events_controller_button_released
```

<code>.released</code> runs a function when the specified button is released. Once it is used, the function will run automatically each time that button is released.

**Usage:**<br>
One of the available button objects can be used with this method:

![The front and back side of the V5 Controller with the buttons highlighted in yellow. On the surface of the controller are up, down, left, and right arrow buttons on the left, and X, A, B, Y buttons clockwise from 12 o'clock on the right. On the back side of the controller are L1, L2, R1, and R2 on the left and right sides respectively.](/_static/img/controller/v5-controller-buttons-sticks-callout.png)

| Button | Command |
| :----: | :------ |
| <code>buttonA</code> | <code>controller_1.buttonA.released(callback, arg)</code> — The **A** button |
| <code>buttonB</code> | <code>controller_1.buttonB.released(callback, arg)</code> — The **B** button |
| <code>buttonX</code> | <code>controller_1.buttonX.released(callback, arg)</code> — The **X** button |
| <code>buttonY</code> | <code>controller_1.buttonY.released(callback, arg)</code> — The **Y** button |
| <code>buttonDown</code> | <code>controller_1.buttonDown.released(callback, arg)</code> — The **Down** button |
| <code>buttonUp</code> | <code>controller_1.buttonUp.released(callback, arg)</code> — The **Up** button |
| <code>buttonLeft</code> | <code>controller_1.buttonLeft.released(callback, arg)</code> — The **Left** button |
| <code>buttonRight</code> | <code>controller_1.buttonRight.released(callback, arg)</code> — The **Right** button |
| <code>buttonL1</code> | <code>controller_1.buttonL1.released(callback, arg)</code> — The **L1** button |
| <code>buttonL2</code> | <code>controller_1.buttonL2.released(callback, arg)</code> — The **L2** button |
| <code>buttonR1</code> | <code>controller_1.buttonR1.released(callback, arg)</code> — The **R1** button |
| <code>buttonR2</code> | <code>controller_1.buttonR2.released(callback, arg)</code> — The **R2** button |

| Parameter | Description |
| :-------: | :---------- |
| <code>callback</code> | A previously defined [function](Logic/Functions.md) to run each time the specified button is released. |
| <code>arg</code> | Optional. A tuple containing arguments to pass to the callback function. See [Using Events with Parameters](Logic/Events.md#using-events-with-parameters) for more information. |

```python
# Drive backward when A is released
def back_up():
    drivetrain.drive_for(REVERSE, 100, MM)

controller_1.buttonA.released(back_up)
```

### .changed

```{vexcode_new}
id: v5_events_controller_axis_changed
```

<code>.changed</code> runs a function when the joystick's position changes along the specified axis. Once it is used, the function will run automatically each time the joystick's position changes along that axis.

**Usage:**<br>
One of the available axis objects can be used with this method:

![A VEX V5 Controller with the axes around the joysticks labeled. Axis 1 and 2 are around the right joystick, and Axis 3 and 4 are around the left.](/_static/img/controller/v5-controller-stick-axis-new-highlight.png)

| Axis | Command |
| :--: | :------ |
| <code>axis1</code> | <code>controller_1.axis1.changed(callback, arg)</code> — The right joystick's horizontal axis |
| <code>axis2</code> | <code>controller_1.axis2.changed(callback, arg)</code> — The right joystick's vertical axis |
| <code>axis3</code> | <code>controller_1.axis3.changed(callback, arg)</code> — The left joystick's vertical axis |
| <code>axis4</code> | <code>controller_1.axis4.changed(callback, arg)</code> — The left joystick's horizontal axis |

| Parameter | Description |
| :-------: | :---------- |
| <code>callback</code> | A previously defined [function](Logic/Functions.md) to run each time the joystick's position changes along the specified axis. |
| <code>arg</code> | Optional. A tuple containing arguments to pass to the callback function. See [Using Events with Parameters](Logic/Events.md#using-events-with-parameters) for more information. |

```python
# Play a sound when the left joystick moves
def tada_sound():
    brain.play_sound(SoundType.TADA)

controller_1.axis4.changed(tada_sound)
```

## Constructors

### Controller

<code>Controller</code> creates a Controller object. Manually creating a Controller object is only needed when configuring a controller outside of VEXcode.

**Usage:**<br>
<code>Controller(controller_type)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>controller_type</code> | Optional. The Controller type to create: <code>PRIMARY</code> for the primary Controller connected to the Brain or <code>PARTNER</code> for the second Controller connected to the Brain. |

```python
# Create the primary Controller
controller_1 = Controller(PRIMARY)
```

```python
# Create a partner Controller
controller_2 = Controller(PARTNER)
```
