---
title: Light Sensor | VEX V5 - Python API
description: Explore the Python API reference for the Light Sensor used in VEXcode with VEX V5. Find detailed descriptions for its methods and usages.
---


```{highlight} python
:linenothreshold: 5
```

# Light Sensor

```{contents}
:local: true
```

## Introduction

The **Light Sensor** measures the brightness of light reflected from or shining on an object. It outputs an analog value that represents how much light is detected.

![The VEX V5 Light Sensor.](/_static/img/sensing/light-sensor.png)

This page uses <code>light_sensor</code> as the example Light Sensor name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>brightness</code>](#brightness) – Returns the amount of light detected by the Light Sensor as a percent.
- [<code>changed</code>](#changed) – Registers a function to be called whenever the Light Sensor's brightness value changes.

**Constructor – Manually initialize a Light Sensor.**
- [<code>Light</code>](#light-1) – Create a Light Sensor.

## brightness

```{vexcode}
id: 3-wire_light_brightness
```

```{vexcode_new}
id: v5_sensing_light_brightness
```

<code>brightness</code> returns the amount of light detected by the Light Sensor as an [<code>integer</code>](../Logic/Variables.md#integer). This can be used to check if an object is bright enough to accurately report other visual data.

**Usage:**<br>
<code>light_sensor.brightness(units)</code>

| Parameter | Description |
|:-:|--|
| <code>units</code> | Optional. The unit to return the brightness with: <code>PERCENT</code> (default). |

## changed

<code>changed</code> registers a function to be called whenever the Light Sensor's brightness value changes.

**Usage:**<br>
<code>light_sensor.changed(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when the Light Sensor's brightness value changes. |
| <code>arg</code> | Optional. A [<code>tuple</code>](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Brightness changed")

# Call my_function whenever the brightness changes
light_sensor.changed(my_function)
```

## Constructor

Constructors are used to manually create <code>Light</code> objects, which are necessary for configuring a Light Sensor outside of VEXcode.

### Light

<code>Light</code> creates a Light Sensor.

**Usage:**<br>
<code>Light(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Light Sensor is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create a Light Sensor in Port A
light_sensor = Light(brain.three_wire_port.a)
```
