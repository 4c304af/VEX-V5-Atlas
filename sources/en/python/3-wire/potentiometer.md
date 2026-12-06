---
title: Potentiometer | VEX V5 - Python API
description: Explore the Python API reference for the Potentiometer used in VEXcode with VEX V5. Find detailed descriptions for its method and usage.
---

```{highlight} python
:linenothreshold: 5
```

# Potentiometer

```{contents}
:local: true
```

## Introduction

The **Potentiometer** is an analog sensor that measures the angular position of a rotating shaft. It outputs a voltage proportional to its position.

Depending on the Potentiometer version, the amount of rotation it can detect varies:
- Potentiometer – Up to 250 degrees
- Potentiometer V2 – 330 degrees (Continuous)

| ![The VEX V5 Potentiometer V1.](/_static/img/sensing/potentiometer-first.png) | ![The VEX V5 Potentiometer V2.](/_static/img/sensing/potentiometer.png) |
|:---:|:---:|
| Potentiometer | Potentiometer V2 |

This page uses <code>potentiometer_a</code> as the example Potentiometer name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>angle</code>](#angle) – Returns the angular position of the Potentiometer in degrees or as a percent.
- [<code>changed</code>](#changed) – Registers a function to be called whenever the Potentiometer's value changes.

**Constructors – Manually initialize a Potentiometer or Potentiometer V2.**
- [<code>PotentiometerV2</code>](#potentiometerv2) – Create a Potentiometer V2.
- [<code>Potentiometer</code>](#potentiometer-1) – Create a Potentiometer.

## angle

```{vexcode}
id: 3-wire_potentiometer_angle
```

```{vexcode}
id: v5_3-wire_potentiometer_angle
```

```{vexcode_new}
id: v5_sensing_potentiometer_angle
```

<code>angle</code> returns the angular position of the Potentiometer in degrees or as a percent.

**Usage:**<br>
<code>potentiometer_a.angle(units)</code>

| Parameter | Description |
|:-:|--|
| <code>units</code> | The unit of measurement:<ul><li><code>DEGREES</code> (default)<ul><li>0.0 to 250.0 for a Potentiometer</li><li>0.0 to 330.0 for a Potentiometer V2</li></ul><li><code>PERCENT</code> – The position as a percentage of full rotation (0 to 100%)</li></ul> |

## changed
<code>changed</code> registers a function to be called whenever the Potentiometer's value changes.

**Usage:**<br>
<code>changed(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when the Potentiometer's value changes. |
| <code>arg</code> | Optional. A [<code>tuple</code>](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Value changed!")

# Call my_function whenever potentiometer_a's angle changes
potentiometer_a.changed(my_function)
```

## Constructors

Constructors are used to manually create <code>PotentiometerV2</code> and <code>Potentiometer</code> objects, which are necessary for configuring Potentiometers outside of VEXcode.

### PotentiometerV2

<code>PotentiometerV2</code> creates a V5 Potentiometer V2.

**Usage:**<br>
<code>PotentiometerV2(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Potentiometer V2 is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create a Potentiometer V2 in Port A
potentiometer_a = PotentiometerV2(brain.three_wire_port.a)
```

### Potentiometer

<code>Potentiometer</code> creates a Potentiometer.

**Usage:**<br>
<code>Potentiometer(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Potentiometer is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create a Potentiometer in Port A
potentiometer_a = Potentiometer(brain.three_wire_port.a)
```
