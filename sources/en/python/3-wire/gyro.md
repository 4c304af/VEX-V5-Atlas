---
title: Gyro Sensor | VEX V5 - Python API
description: Explore the Python API reference for Gyro Sensors in VEX V5. Find detailed descriptions for blocks, parameters, and usage examples to code a Gyro Sensor.
---

```{highlight} python
:linenothreshold: 5
```

# Gyro Sensor

```{contents}
:local: true
```

## Introduction

The **Gyro Sensor** measures the heading and the rotation of the robot.

The Gyro Sensor category will only appear when the sensor is configured independently, not as part of a drivetrain configuration, in the Devices window.

This page uses <code>gyro_sensor</code> as the example Gyro Sensor name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>calibrate</code>](#calibrate) – Calibrates the configured Gyro Sensor.
- [<code>set_heading</code>](#set-heading) – Changes the Gyro Sensor's current heading to a new heading.
- [<code>set_rotation</code>](#set-rotation) – Changes the Gyro Sensor's current rotation to a new rotation.
- [<code>heading</code>](#heading) – Returns the Gyro Sensor's heading angle as a [<code>float</code>](../Logic/Variables.md#float).
- [<code>rotation</code>](#rotation) – Returns how much the Gyro Sensor has rotated since the project started as a [<code>float</code>](../Logic/Variables.md#float).

**Constructor – Manually initialize a Gyro Sensor.**
- [<code>Gyro</code>](#gyro) – Create a Gyro Sensor.

## calibrate

```{vexcode}
id: 3-wire_gyro_calibrate
```

```{vexcode_new}
id: v5_sensing_gyro_calibrate
```

<code>calibrate</code> calibrates the Gyro Sensor. All subsequent methods will wait for the calibration to complete before executing. Calibration is an internal procedure that measures and compensates for sensor noise and drift over a specified period. During this time, the sensor must remain completely still (i.e., on a stable surface without any external movement). Movement during calibration will produce inaccurate results.

**Usage:**<br>
<code>gyro_sensor.calibrate()</code>


| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## set_heading

```{vexcode}
id: 3-wire_gyro_set_heading
```

```{vexcode_new}
id: v5_sensing_gyro_set_heading
```

A heading is the direction the sensor is facing, measured in degrees. <code>set_heading</code> changes the Gyro Sensor's current heading to a new heading value.

For example, if the sensor has turned to face right, setting the heading to 0 degrees makes that right-facing position the new 0 degrees. Then the sensor can track other headings based on that new heading.

**Usage:**<br>
<code>gyro_sensor.set_heading(value, units)</code>

| Parameters | Description                                                                  |
| :--------: | :--------------------------------------------------------------------------- |
| <code>value</code> | The heading value, in degrees, to set for the sensor. This can be a value from 0 to 359.99. |
|   units  | Optional. The heading unit: <code>DEGREES</code> |

## set_rotation

```{vexcode}
id: v5_3-wire_gyro_set_rotation
```

```{vexcode_new}
id: v5_sensing_gyro_set_rotation
```

Rotation is how much the sensor has turned, measured in degrees. At the beginning of a project, the rotation value is set to 0 degrees. <code>set_rotation</code> changes the Gyro Sensor's current rotation to a new value.

For example, if the sensor has made two full turns to the right, its rotation value will be 720 degrees. Setting the rotation to 0 degrees will reset that rotation from 720 to 0 degrees. Then the sensor can track rotations based on that new value.

**Usage:**<br>
<code>gyro_sensor.set_rotation(value, units)</code>

| Parameters | Description                                                                  |
| :--------: | :--------------------------------------------------------------------------- |
| <code>value</code> | The rotation value, in degrees, to set for the sensor. This can be an [<code>integer</code>](../Logic/Variables.md#integer) or a decimal [<code>float</code>](../Logic/Variables.md#float). |
|   units  | Optional. The rotation unit: <code>DEGREES</code> |

## heading

```{vexcode}
id: 3-wire_gyro_heading
```

```{vexcode_new}
id: v5_sensing_gyro_heading
```

A heading is the direction the sensor is facing, measured in degrees. <code>heading</code> returns that heading as a [<code>float</code>](../Logic/Variables.md#float) from 0 to 359.99 degrees.

The starting heading is 0 degrees.

**Usage:**<br>
<code>gyro_sensor.heading(units)</code>

| Parameters | Description |
|:-|--|
|   units  | Optional. The heading unit: <code>DEGREES</code> |

## rotation

```{vexcode}
id: 3-wire_gyro_rotation
```

```{vexcode_new}
id: v5_sensing_gyro_rotation
```

Rotation is how much the sensor has turned, measured in degrees. At the beginning of a project, the rotation value is set to 0 degrees. <code>rotation</code> returns the Gyro Sensor's current rotation.

Turning right increases the rotation, and turning left decreases the rotation. For example, making two full turns to the right will return a rotation of 720 degrees.

**Usage:**<br>
<code>gyro_sensor.rotation(units)</code>

| Parameters | Description |
|:-|--|
|   units  | Optional. The rotation unit: <code>DEGREES</code> |

## Constructor

Constructors are used to manually create <code>Gyro</code> objects, which are necessary for configuring a Gyro Sensor outside of VEXcode.

### Gyro

<code>Gyro</code> creates a Gyro Sensor.

**Usage:**<br>
<code>Gyro(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Gyro Sensor is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create a Gyro Sensor in Port A
gyro_sensor = Gyro(brain.three_wire_port.a)
```
