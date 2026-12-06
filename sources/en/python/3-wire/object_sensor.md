---
title: Object Sensor | VEX V5 - Python API
description: Explore the Python API reference for the Object Sensor used with VEX V5. Find detailed descriptions for methods and usages.
---


```{highlight} python
:linenothreshold: 5
```

# Object Sensor

```{contents}
:local: true
```

## Introduction

The **Object Sensor** is an infrared (IR) proximity sensor that detects when an object is close by using reflected IR light.

![The VEX Object Sensor.](/_static/img/sensing/object_sensor.png)

This page uses <code>object_sensor</code> as the example Object Sensor name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>reflectivity</code>](#reflectivity) – Returns an [<code>integer</code>](../Logic/Variables.md#integer) that represents the amount of light reflected from the object as a percent.
- [<code>is_object_detected</code>](#is-object-detected) – Returns whether the Object Sensor is detecting an object.
- [<code>set_threshold</code>](#set-threshold) – Sets the amount of reflected light needed before an object is considered to be detected.
- [<code>object_detected</code>](#object-detected) – Registers a function to be called whenever the Object Sensor detects a new object.
- [<code>object_lost</code>](#object-lost) – Registers a function to be called whenever the Object Sensor loses a detected object.
- [<code>changed</code>](#changed) – Registers a function to be called whenever the Object Sensor's value changes.

**Constructor – Manually initialize an Object Sensor.**
- [<code>ObjectDetector</code>](#objectdetector) – Create an Object Sensor.

## reflectivity

<code>reflectivity</code> returns an [<code>integer</code>](../Logic/Variables.md#integer) that represents the amount of light reflected from the object as a percent.

**Note:**
- 0% reflectivity means the object is very dark.
- 100% reflectivity means the object is very bright.

**Usage:**<br>
<code>object_sensor.reflectivity()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

```python
# Drive forward when the reflectivity is greater than 50%.
while True:
    if object_sensor.reflectivity() > 50:
        drivetrain.drive(FORWARD)
    else:
        drivetrain.stop()
    wait(5, MSEC)
```

## is_object_detected

<code>is_object_detected</code> returns whether the Object Sensor is detecting an object.
- <code>True</code> – The Object Sensor is detecting an object.
- <code>False</code> – The Object Sensor is not detecting an object.

**Usage:**<br>
<code>object_sensor.is_object_detected()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

```python
# Drive forward when the object sensor is detecting an object.
while True:
    if object_sensor.is_object_detected():
        drivetrain.drive(FORWARD)
    else:
        drivetrain.stop()
    wait(5, MSEC)
```

## set_threshold

<code>set_threshold</code> sets the amount of reflected light needed as a percent before an object is considered to be detected.

**Usage:**<br>
<code>object_sensor.set_threshold(value)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>value</code> | The reflectivity value required before an object is considered to be detected, from 0 to 100. |

```python
# Set the reflectivity threshold to 50%.
object_sensor.set_threshold(50)
# Drive forward when the object sensor is detecting an object.
while True:
    if object_sensor.is_object_detected():
        drivetrain.drive(FORWARD)
    else:
        drivetrain.stop()
    wait(5, MSEC)
```

## object_detected

<code>object_detected</code> registers a function to be called whenever the Object Sensor detects a new object.

**Usage:**<br>
<code>object_sensor.object_detected(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when the Object Sensor detects a new object. |
| <code>arg</code> | Optional. A [<code>tuple</code>](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Object detected.")

# Call my_function whenever object_sensor detects an object
object_sensor.object_detected(my_function)
```

## object_lost

<code>object_lost</code> registers a function to be called whenever the Object Sensor loses a detected object.

**Usage:**<br>
<code>object_sensor.object_lost(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when the Object Sensor loses a detected object. |
| <code>arg</code> | Optional. A [<code>tuple</code>](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Object lost.")

# Call my_function whenever object_sensor loses an object
object_sensor.object_lost(my_function)
```

## changed

<code>changed</code> registers a function to be called whenever the Object Sensor's value changes.

**Usage:**<br>
<code>object_sensor.changed(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when the Object Sensor's value changes. |
| <code>arg</code> | Optional. A [<code>tuple</code>](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Reflectivity changed.")

# Call my_function whenever object_sensor's value changes
object_sensor.changed(my_function)
```

## Constructors

Constructors are used to manually create <code>ObjectDetector</code> objects, which are necessary for configuring Object Sensors.

### ObjectDetector

<code>ObjectDetector</code> creates an Object Sensor.

**Usage:**<br>
<code>ObjectDetector(port, reverse_det)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Object Sensor is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |
| <code>reverse_det</code> | Optional. Whether to reverse the detection logic: <ul><li><code>True</code> – When an object is lost, return that an object is detected, and when an object is detected, return that it is lost.</li><li><code>False</code> (default) – When an object is lost, return that an object is lost, and when an object is detected, return that it is detected.</li></ul> |

```python
# Create an Object Sensor in Port A
object_sensor = ObjectDetector(brain.three_wire_port.a)
```
