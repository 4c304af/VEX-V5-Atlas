---
title: Digital In | VEX V5 - Python API
description: Explore the Python API reference for receiving information from the Digital In device to be used in VEXcode with VEX V5. Find detailed descriptions for its methods and usages.
---

```{highlight} python
:linenothreshold: 5
```

# Digital In

```{contents}
:local: true
```

## Introduction


The **Digital In** 3-Wire device allows the V5 Brain to read a digital signal from an external source, such as a switch or sensor. It detects whether the input line is **high** (receiving 5V) or **low** (receiving 0V). This can be used to determine on/off states or trigger events in a project.

This page uses <code>dig_in</code> as the example Digital In device name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>value</code>](#value) – Returns an [<code>integer</code>](../Logic/Variables.md#integer) indicating whether the received signal is high or low.
- [<code>high</code>](#high) – Registers a function to be called whenever the Digital In device sends a high signal (approximately 5V).
- [<code>low</code>](#low) – Registers a function to be called whenever the Digital In device sends a low signal (approximately 0V).

**Constructor – Manually initialize and configure a Digital In device.**
- [<code>DigitalIn</code>](#digitalin) – Create a Digital In device.

## value

```{vexcode}
id: 3-wire_digital_in_value
```

```{vexcode_new}
id: v5_sensing_digital_in_value
```

<code>value</code> returns an [<code>integer</code>](../Logic/Variables.md#integer) indicating whether the received signal is high or low.
- <code>1</code> – The Digital In port is receiving a high signal (approximately 5V).
- <code>0</code> – The Digital In port is receiving a low signal (approximately 0V).

**Usage:**<br>
<code>dig_in.value()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## high

<code>high</code> registers a function to be called whenever the Digital In device sends a high signal (approximately 5V).

**Usage:**<br>
<code>dig_in.high(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when a high signal is received. |
| <code>arg</code> | Optional. A [<code>tuple</code>](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("High")

# Call my_function whenever dig_in is high
dig_in.high(my_function)
```

## low

<code>low</code> registers a function to be called whenever the Digital In device sends a low signal (approximately 0V).

**Usage:**<br>
<code>dig_in.low(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when a low signal is received. |
| <code>arg</code> | Optional. A [<code>tuple</code>](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Low")

# Call my_function whenever dig_in is low
dig_in.low(my_function)
```

## Constructor

Constructors are used to manually create <code>DigitalIn</code> objects, which are necessary for configuring a Digital In device outside of VEXcode.

### DigitalIn

<code>DigitalIn</code> creates a Digital In device.

**Usage:**<br>
<code>DigitalIn(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Digital In device is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create a Digital In device in Port A
dig_in = DigitalIn(brain.three_wire_port.a)
```
