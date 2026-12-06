---
title: Distance Sensor | VEX V5 - Python API
description: Explore the Python API reference for the Distance Sensor used in VEXcode with VEX V5. Find detailed descriptions for its methods, parameters, and usages.
---

```{highlight} python
:linenothreshold: 5
```

# Distance Sensor

```{contents}
:local: true
```

## Introduction

The **Distance Sensor** can detect whether an object is in front of the sensor and return how far away that object is. It can also return the detected object's relative velocity and estimate whether the object is small, medium, or large.

The Distance Sensor operates over a range of 20 mm to 2000 mm.

Below 200mm, accuracy is approximately ±15mm. Above 200mm, accuracy improves to about 5%.

The Distance Sensor uses a Class 1 laser. Detection is directed straight ahead and is classroom-safe.

![The Distance Sensor.](/_static/img/sensing/distance-sensor.png)

This page uses <code>distance_sensor</code> as the example Distance Sensor name. Replace it with your own configured name as needed.

Below is a list of available methods:

- [<code>object_distance</code>](#object-distance) — Returns the distance between the Distance Sensor and the nearest detected object.
- [<code>object_velocity</code>](#object-velocity) — Returns how quickly the detected object is moving toward or away from the Distance Sensor.
- [<code>object_size</code>](#object-size) — Returns the estimated size of the detected object.
- [<code>is_object_detected</code>](#is_object_detected) — Returns whether the Distance Sensor currently detects an object.
- [<code>changed</code>](#changed) — Registers a function to run whenever the Distance Sensor's value changes.

**Constructor — Manually initialize a Distance Sensor.**
- [<code>Distance</code>](#distance) — Creates a Distance Sensor.

## object_distance

```{vexcode}
id: v5_sensing_distance_object_distance
```

```{vexcode_new}
id: v5_sensing_distance_object_distance
```

<code>object_distance</code> returns the distance between the Distance Sensor and the nearest detected object as a decimal (float).

**Usage:**<br>
<code>distance_sensor.object_distance(units)</code>

| Parameters | Description |
|:-|--|
| <code>units</code> | Optional. The distance unit: <code>MM</code> (default, 20 mm to 2000 mm) or <code>INCHES</code> (0.78 inches to 78.74 inches). |

```python
# Drive forward until the object is within 50 mm away
drivetrain.drive(FORWARD)
while not distance_sensor.object_distance(MM) < 50:
  pass
drivetrain.stop()
```

## object_velocity

```{vexcode}
id: v5_sensing_distance_object_velocity
```

```{vexcode_new}
id: v5_sensing_distance_object_velocity
```

<code>object_velocity</code> returns the relative velocity of the detected object as a decimal (float) in m/s (meters per second).

Velocity shows how quickly the object is moving toward or away from the Distance Sensor. A value near 0 means the object is not moving much relative to the sensor.

**Usage:**<br>
<code>distance_sensor.object_velocity()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## object_size

```{vexcode}
id: v5_sensing_distance_object_size
```

```{vexcode_new}
id: v5_sensing_distance_object_size
```

<code>object_size</code> returns the estimated size of the object detected by the Distance Sensor.

The Distance Sensor estimates object size based on how much of the sensor's view is taken up by the detected object.
- <code>ObjectSizeType(0, "NONE")</code> — No object is detected.
- <code>ObjectSizeType(1, "SMALL")</code> — A small object is detected.
- <code>ObjectSizeType(2, "MEDIUM")</code> — A medium object is detected.
- <code>ObjectSizeType(3, "LARGE")</code> — A large object is detected.

**Usage:**<br>
<code>distance_sensor.object_size()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |


## is_object_detected

```{vexcode}
id: v5_sensing_distance_found_object
```

```{vexcode_new}
id: v5_sensing_distance_is_object_detected
```

<code>is_object_detected</code> returns whether the Distance Sensor currently detects an object.
- <code>True</code> — The Distance Sensor detects an object.
- <code>False</code> — The Distance Sensor does not detect an object.

**Usage:**<br>
<code>distance_sensor.is_object_detected()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

```python
# Drive forward until the object is within 50 mm away
while True:
  drivetrain.drive(FORWARD)
  if distance_sensor.is_object_detected():
    if distance_sensor.object_distance(MM) < 50:
      drivetrain.stop()
      break
```

## changed

<code>changed</code> registers a function to be called whenever the Distance Sensor's value changes.

**Usage:**<br>
<code>distance_sensor.changed(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when the Distance Sensor's value changes. |
| <code>arg</code> | Optional. A tuple containing arguments to pass to the callback function. See [Using Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Distance changed")

# Call my_function whenever distance_sensor's value changes
distance_sensor.changed(my_function)
```

## Constructor

Constructors are used to manually create <code>Distance</code> objects, such as when configuring a Distance Sensor outside of VEXcode.

### Distance

<code>Distance</code> creates a Distance Sensor object.

**Usage:**<br>
<code>Distance(smartport)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>smartport</code> | The Smart Port that the Distance Sensor is connected to, written as <code>Ports.PORTx</code>, where <code>x</code> is the port number. |

```python
# Create a Distance Sensor in Port 10
distance_sensor = Distance(Ports.PORT10)
```
