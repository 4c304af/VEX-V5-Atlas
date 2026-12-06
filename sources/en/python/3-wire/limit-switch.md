---
title: Limit Switch | VEX V5 - Python API
description: Explore the Python API reference for Limit Switches used in VEXcode with VEX V5. Find detailed descriptions for its methods and usages.
---

```{highlight} python
:linenothreshold: 5
```

# Limit Switch

```{contents}
:local: true
```

## Introduction


The **Limit Switch** is a small digital sensor that detects physical contact with an object.

![The VEX V5 Limit Switch.](/_static/img/sensing/limit_switch.png)

This page uses <code>limit_switch</code> as the example Limit Switch name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>pressing</code>](#pressing) – Returns whether the specified Limit Switch is being pressed.
- [<code>pressed</code>](#pressed) – Registers a function to be called whenever the Limit Switch is pressed.
- [<code>released</code>](#released) – Registers a function to be called whenever the Limit Switch is released.

**Constructor – Manually initialize a Limit Switch.**
- [<code>Limit</code>](#limit) – Create a Limit Switch.

## pressing

```{vexcode}
id: v5_3-wire_limit_pressing
```

```{vexcode_new}
id: v5_sensing_limit_pressing
```

<code>pressing</code> returns a [<code>Boolean</code>](../Logic/Variables.md#boolean) indicating whether the Limit Switch is currently being pressed. This can be used to check if the robot bumps into other objects.

- <code>True</code> – The Limit Switch is being pressed.
- <code>False</code> – The Limit Switch is not being pressed.


**Usage:**<br>
<code>limit_switch.pressing()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |


```python
# Display a message after limit_switch is pressed
while not limit_switch.pressing():
  pass

brain.screen.print("Limit Switch pressed!")
```

## pressed

```{vexcode}
id: 3-wire_limit_pressed
```

```{vexcode_new}
id: v5_events_limit_pressed
```

<code>pressed</code> registers a function to be called whenever the Limit Switch is pressed.

**Usage:**<br>
<code>limit_switch.pressed(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when the Limit Switch is pressed. |
| <code>arg</code> | Optional. A [<code>tuple</code>](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Pressed")

# Call my_function whenever limit_switch is pressed
limit_switch.pressed(my_function)
```

## released

```{vexcode}
id: 3-wire_limit_released
```

```{vexcode_new}
id: v5_events_limit_released
```

<code>released</code> registers a function to be called whenever the Limit Switch is released.

**Usage:**<br>
<code>limit_switch.released(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when the Limit Switch is released. |
| <code>arg</code> | Optional. A [<code>tuple</code>](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Pressed")

# Call my_function whenever limit_switch is released
limit_switch.released(my_function)
```

## Constructor

Constructors are used to manually create <code>Limit</code> objects, which are necessary for configuring a Limit Switch outside of VEXcode.

### Limit

<code>Limit</code> creates a Limit Switch.

**Usage:**<br>
<code>Limit(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Limit Switch is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create a Limit Switch in Port A
light_switch = Limit(brain.three_wire_port.a)
```
