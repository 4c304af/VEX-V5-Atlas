---
title: Accelerometer | VEX V5 - Python API
description: Explore the Python API reference for the Accelerometer used in VEXcode with VEX V5. Find detailed descriptions for its methods and usages.
---

```{highlight} python
:linenothreshold: 5
```

# Accelerometer

```{contents}
:local: true
```

## Introduction

The Accelerometer measures the acceleration of the robot along one or more axes. The sensor outputs an analog voltage that changes based on acceleration in G-forces (G).

A jumper on the Accelerometer determines its sensitivity range:
- **2G** – Measures acceleration from -2G to +2G
- **6G** – Measures acceleration from -6G to +6G

![The VEX V5 Analog accelerometer.](/_static/img/sensing/accelerometer.png)

This page uses <code>accel_a</code> as the example Accelerometer name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>acceleration</code>](#acceleration) – Returns the acceleration detected by the Accelerometer in Gs.
- [<code>changed</code>](#changed) – Registers a function to be called whenever the Accelerometer's value changes.

**Constructor – Manually initialize and configure an Accelerometer.**
- [<code>Accelerometer</code>](#accelerometer-1) – Create an Accelerometer.


## acceleration

```{vexcode}
id: v5_3-wire_acceleration
```

```{vexcode_new}
id: v5_sensing_accelerometer_acceleration
```

<code>acceleration</code> returns the acceleration measured in Gs as a decimal [<code>float</code>](../Logic/Variables.md#float).

**Usage:**<br>
<code>accel_a.acceleration()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## changed

<code>changed</code> registers a function to be called whenever the Accelerometer's value changes.

**Usage:**<br>
<code>accel_a.changed(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when the Accelerometer's value changes. |
| <code>arg</code> | Optional. A [<code>tuple</code>](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Using Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Value changed")

# Call my_function whenever accel_a's value changes
accel_a.changed(my_function)
```

## Constructor

Constructors are used to manually create <code>Accelerometer</code> objects, which are necessary for configuring an Accelerometer outside of VEXcode.

### Accelerometer

<code>Accelerometer</code> creates an Accelerometer.

**Usage:**<br>
<code>Accelerometer(port, sensitivity)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Accelerometer is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |
| <code>sensitivity</code>    | **Optional.** Whether to enable high sensitivity mode on the Accelerometer: <code>True</code> enables high sensitivity (+/- 2g). <code>False</code> (default) enables low sensitivity (+/- 6g). |

```python
# Create a high sensitivity Accelerometer in Port A
accel_a = Accelerometer(brain.three_wire_port.a, True)
```
