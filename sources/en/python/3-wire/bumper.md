---
title: Bumper Switch | VEX V5 - Python API
description: Explore the Python API reference for Bumper Switches used in VEXcode with VEX V5. Find detailed descriptions for its methods and usages.
---

```{highlight} python
:linenothreshold: 5
```

# Bumper Switch

```{contents}
:local: true
```

## Introduction

The **Bumper Switch** is a mechanical switch that completes a circuit when pressed, allowing the robot to detect presses and releases.

![The VEX V5 Bumper Switch is a 3-wire device with a wide black base to attach it to a robot, and red pressable button on top.](/_static/img/sensing/bumper_switch_1_new_image.png)

This page uses <code>bumper_switch</code> as the example Bumper Switch name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>pressing</code>](#pressing) – Returns whether the Bumper Switch is being pressed.
- [<code>pressed</code>](#pressed) – Registers a function to be called whenever the Bumper Switch is pressed.
- [<code>released</code>](#released) – Registers a function to be called whenever the Bumper Switch is released.

**Constructor – Manually initialize and configure a Bumper Switch.**
- [<code>Bumper</code>](#bumper) – Create a Bumper Switch.

## pressing

```{vexcode}
id: 3-wire_bumper_pressing
```

```{vexcode_new}
id: v5_sensing_bumper_pressing
```

<code>pressing</code> returns a [<code>Boolean</code>](../Logic/Variables.md#boolean) indicating whether the Bumper Switch is currently being pressed. This can be used to check if the robot bumps into other objects.

- <code>True</code> – The Bumper Switch is being pressed.
- <code>False</code> – The Bumper Switch is not being pressed.


**Usage:**<br>
<code>bumper_switch.pressing()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

```python
# Display a message after bumper_switch is pressed
while not bumper_switch.pressing():
  pass

brain.screen.print("Bumper Switch pressed!")
```

## pressed

```{vexcode}
id: v5_3-wire_bumper_pressed
```

```{vexcode_new}
id: v5_events_bumper_pressed
```

<code>pressed</code> registers a function to be called whenever the Bumper Switch is pressed.

**Usage:**<br>
<code>bumper_switch.pressed(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when the Bumper Switch is pressed. |
| <code>arg</code> | Optional. A [<code>tuple</code>](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Pressed")

# Call my_function whenever bumper_switch is pressed
bumper_switch.pressed(my_function)
```

## released

```{vexcode}
id: sensing_when_brain_screen_released
```

```{vexcode_new}
id: v5_events_bumper_released
```

<code>released</code> registers a function to be called whenever the Bumper Switch is released.

**Usage:**<br>
<code>bumper_switch.released(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when the Bumper Switch is released. |
| <code>arg</code> | Optional. A [<code>tuple</code>](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Released")

# Call my_function whenever bumper_switch is released
bumper_switch.released(my_function)
```

## Constructor

Constructors are used to manually create <code>Bumper</code> objects, which are necessary for configuring a Bumper Switch outside of VEXcode.

### Bumper

<code>Bumper</code> creates a Bumper Switch.

**Usage:**<br>
<code>Bumper(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Bumper Switch is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create a Bumper Switch in Port A
bumper_switch = Bumper(brain.three_wire_port.a)
```
