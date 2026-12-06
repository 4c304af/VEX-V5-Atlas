---
title: Analog | VEX V5 - Python API
description: Explore the Python API reference for Analog devices used with VEX V5. Find detailed descriptions for methods and usages.
---

```{highlight} python
:linenothreshold: 5
```

# Analog

```{contents}
:local: true
```

## Introduction

An **Analog** device reads continuous voltage signals from legacy VEX 3-pin analog sensors, allowing the V5 Brain to measure values across a range instead of **high** or **low** states like with [DigitalIn](digital-in.md).

Example sensors are:
- [Accelerometer](accelerometer.md)
- [Gyro Sensor](gyro.md)
- [Light Sensor](light-sensor.md)
- [Line Tracker](line-tracker.md)
- [Potentiometer](potentiometer.md)

This page uses <code>analog_a</code> as the example Analog device's name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>value</code>](#value) – Returns the value of the analog device.
- [<code>changed</code>](#changed) – Registers a function to be called whenever the analog device's value changes.

**Constructor – Manually initialize and configure an Analog device.**
- [<code>AnalogIn</code>](#analogin) – Create an Analog device.

## value

<code>value</code> returns the value of the analog device representing the voltage signals from different sensors.

**Usage:**<br>
<code>analog_a.value(units)</code>

| Parameter | Description |
|:-:|--|
|   <code>units</code>  | Optional. The units to represent the value:<ul><li><code>PERCENT</code></li><li><code>AnalogUnits.EIGHTBIT</code> – Measure in an 8-bit analog value.</li><li><code>AnalogUnits.TENBIT</code> – Measure in a 10-bit analog value.</li><li><code>AnalogUnits.TWELVEBIT</code> (default) – Measure in a 12-bit analog value.</li></ul> |

## changed

<code>changed</code> registers a function to be called whenever the analog device's value changes.

**Usage:**<br>
<code>analog_a.changed(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when the analog device's value changes. |
| <code>arg</code> | Optional. A [<code>tuple</code>](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|


```python
def my_function():
  brain.screen.print("Changed")

# Call my_function whenever analog_a's value changes
analog_a.changed(my_function)
```

## Constructor

Constructors are used to create <code>Analog</code> objects, which are necessary for configuring an Analog device.

### AnalogIn

<code>AnalogIn</code> creates an Analog device.

**Usage:**<br>
<code>AnalogIn(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the analog device is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create an analog device in Port A
analog_a = AnalogIn(brain.three_wire_port.a)
```
