---
title: Inertial | VEX V5 - Python API
description: Explore the Python API reference for the Inertial class. Find detailed descriptions for methods, parameters, and usage examples to control the Inertial Sensor.
---


```{highlight} python
:linenothreshold: 5
```

# Inertial

```{contents}
:local: true
```

## Introduction

An Inertial Sensor measures how the robot is moving and turning.

The Inertial Sensor uses two parts to do this. The gyroscope measures turning, such as heading, rotation, gyro rate, and orientation. The accelerometer measures changes in motion, such as speeding up or slowing down along the x-, y-, and z-axes.

To make Inertial commands appear in VEXcode V5, an Inertial Sensor must be configured in the Devices window.

Below is a list of available methods:

**Orientation — Read and control heading, rotation, and sensor calibration.**
- [<code>heading</code>](#heading) — Returns the direction the sensor is facing, from 0 to 359.99 degrees.
- [<code>rotation</code>](#rotation) — Returns how far the sensor has turned.
- [<code>gyro_rate</code>](#gyro-rate) — Returns how fast the sensor is rotating on the selected axis.
- [<code>orientation</code>](#orientation) — Returns the Inertial Sensor's roll, pitch, or yaw angle.
- [<code>set_heading</code>](#set-heading) — Sets the Inertial Sensor's current heading to a new heading value.
- [<code>set_rotation</code>](#set-rotation) — Sets the Inertial Sensor's current rotation to a new rotation value.
- [<code>calibrate</code>](#calibrate) — Calibrates the Inertial Sensor.
- [<code>reset_heading</code>](#reset-heading) — Resets the Inertial Sensor's current heading to 0 degrees.
- [<code>reset_rotation</code>](#reset-rotation) — Resets the Inertial Sensor's current rotation to 0 degrees.
- [<code>is_calibrating</code>](#is-calibrating) — Returns whether the Inertial Sensor is currently calibrating.
- [<code>changed</code>](#changed) — Registers a function to run when the Inertial Sensor's value changes.
- [<code>installed</code>](#installed) — Checks if the Inertial Sensor is installed.

**Motion — Measure acceleration, collisions, and turn direction behavior.**
- [<code>acceleration</code>](#acceleration) — Returns how quickly the sensor is speeding up or slowing down on the selected axis.
- [<code>collision</code>](#collision) — Registers a function to run when the Inertial Sensor detects a collision.
- [<code>set_turn_type</code>](#set-turn-type) — Sets which turn direction returns positive heading values.
- [<code>get_turn_type</code>](#get-turn-type) — Returns which turn direction returns positive heading values.

**Constructor**
- [<code>Inertial</code>](#inertial) – Creates an Inertial Sensor.

## Orientation

### heading

```{vexcode_new}
id: v5_sensing_inertial_heading
```

A heading is the direction the sensor is facing, measured in degrees from 0 to 359.99. <code>heading</code> returns the sensor's current heading as a float.

The starting heading is 0 degrees. If the sensor turns past 359.99 degrees, the heading wraps back to 0 degrees.

**Usage:**<br>
<code>inertial_1.heading(units)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>units</code> | Optional. The heading unit: <code>DEGREES</code> (default) or <code>TURNS</code>|

```python
# Display the heading after turning
drivetrain.turn_for(RIGHT, 450, DEGREES)
brain.screen.print(inertial_1.heading())
```

### rotation

```{vexcode_new}
id: v5_sensing_inertial_rotation
```

Rotation is how much the sensor has turned, measured in degrees. Unlike heading, rotation can increase past 359.99 degrees or decrease below 0 degrees. At the beginning of a project, the rotation value is set to 0 degrees. <code>rotation</code> returns the Inertial Sensor's current rotation as a float.

Turning right increases the rotation, and turning left decreases the rotation. For example, making two full turns to the right will return a rotation of 720 degrees. Turning one full turn to the left from 0 degrees will return a rotation of -360 degrees.

**Usage:**<br>
<code>inertial_1.rotation(units)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>units</code> | Optional. The rotation unit: <code>DEGREES</code> (default) or <code>TURNS</code>|

```python
# Display the rotation after turning
drivetrain.turn_for(RIGHT, 450, DEGREES)
brain.screen.print(inertial_1.rotation())
```

### gyro_rate

```{vexcode_new}
id: v5_sensing_inertial_gyro_rate
```

Gyro rate is how fast the Inertial Sensor is rotating. <code>gyro_rate</code> returns the current rotation speed of the Inertial Sensor on the selected axis as a float.

The value can be positive or negative depending on the direction the sensor is rotating on that axis.

**Usage:**<br>
<code>inertial_1.gyro_rate(axis, units)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>axis</code> | The axis to return the gyro rate from:<ul><li><code>AxisType.XAXIS</code></li><li><code>AxisType.YAXIS</code></li><li><code>AxisType.ZAXIS</code></li></ul> |
| <code>units</code> | Optional. The gyro rate unit: <ul><li><code>VelocityUnits.DPS</code> (default) </li><li><code>VelocityUnits.RPM</code> </li><li><code>VelocityUnits.PERCENT</code> </li></ul> |

```python
# Display the rate of change of
# rotation while turning
drivetrain.turn(RIGHT)
wait(1, SECONDS)
brain.screen.print(inertial_1.gyro_rate(AxisType.ZAXIS, VelocityUnits.DPS))
drivetrain.stop()
```

### orientation

```{vexcode_new}
id: v5_sensing_inertial_orientation
```

Orientation is the Inertial Sensor's current angle on a selected turning axis. <code>orientation</code> returns the roll, pitch, or yaw of the Inertial Sensor, from -180.00 to 180.00 degrees, as a float.

Roll, pitch, and yaw describe different ways the sensor can tilt or turn.

**Usage:**<br>
<code>inertial_1.orientation(type, units)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>type</code> | The orientation angle to return:<ul><li><code>AxisType.PITCH</code></li><li><code>AxisType.ROLL</code></li><li><code>AxisType.YAW</code></li></ul> |
| <code>units</code> | Optional. The orientation unit: <ul><li><code>DEGREES</code> (default) </li><li><code>RotationUnits.TURNS</code> </li></ul> |

```python
# Display the roll, pitch, and yaw of the Brain as it
# is rotated by hand
while True:
    brain.screen.clear_screen()
    brain.screen.print(inertial_1.orientation(AxisType.ROLL, DEGREES))
    brain.screen.next_row()
    brain.screen.print(inertial_1.orientation(AxisType.PITCH, DEGREES))
    brain.screen.next_row()
    brain.screen.print(inertial_1.orientation(AxisType.YAW, DEGREES))
    brain.screen.next_row()
    brain.screen.set_cursor(1, 1)
    wait(0.1, SECONDS)
```


### set_heading

```{vexcode_new}
id: v5_sensing_inertial_set_heading
```

A heading is the direction the sensor is facing, measured in degrees from 0 to 359.99. <code>set_heading</code> changes the Inertial Sensor's current heading to a new heading value.

For example, if the sensor has turned to face right, setting the heading to 0 degrees makes that right-facing position the new 0 degrees. Then the sensor can track other headings based on that new direction.

**Usage:**<br>
<code>inertial_1.set_heading(value, units)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>value</code> | The heading value, in degrees, to set for the sensor. This can be a value from 0 to 359.99. |
| <code>units</code> | Optional. The heading unit: <code>DEGREES</code> (default) or <code>TURNS</code>|

```python
# Turn the robot around
inertial_1.set_heading(180, DEGREES)
drivetrain.turn_to_heading(0)
```

### set_rotation

```{vexcode_new}
id: v5_sensing_inertial_set_rotation
```

Rotation is how much the sensor has turned, measured in degrees. Unlike heading, rotation can increase past 359.99 degrees or decrease below 0 degrees. At the beginning of a project, the rotation value is set to 0 degrees. <code>set_rotation</code> changes the Inertial Sensor's current rotation to a new value.

For example, if the sensor has made two full turns to the right, its rotation value will be 720 degrees. Setting the rotation to 0 degrees will reset that rotation from 720 to 0 degrees. Then the sensor can track rotations based on that new value.

**Usage:**<br>
<code>inertial_1.set_rotation(value, units)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>value</code> | The rotation value, in degrees, to set for the sensor. This can be an integer or a decimal (float). |
| <code>units</code> | Optional. The rotation unit: <code>DEGREES</code> (default) or <code>TURNS</code>|

```python
# Turn the robot around
inertial_1.set_rotation(-180, DEGREES)
drivetrain.turn_to_rotation(0)
```

### calibrate

```{vexcode_new}
id: v5_sensing_inertial_calibrate
```

<code>calibrate</code> calibrates the Inertial Sensor.

Calibration helps the sensor measure turns correctly. Keep the sensor still during calibration. If the sensor moves during calibration, heading, rotation, gyro rate, and orientation values may not measure correctly.

The project will wait until calibration is done before the next line of code runs.

**Usage:**<br>
<code>inertial_1.calibrate()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

```python
# Start calibration.
inertial_1.calibrate()
# Print that the Inertial Sensor is calibrating while
# waiting for it to finish calibrating.
while inertial_1.is_calibrating():
    brain.screen.clear()
    brain.screen.print("Inertial Sensor Calibrating")
    wait(50, MSEC)
```

### reset_heading

<code>reset_heading</code> resets the Inertial Sensor's current heading to 0 degrees.

After this method is used, the sensor's current direction becomes the new 0 degree heading.

**Usage:**<br>
<code>inertial_1.reset_heading()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

### reset_rotation
<code>reset_rotation</code> resets the Inertial Sensor's current rotation to 0 degrees.

After this method is used, the sensor tracks future turns from the new 0 degree rotation value.

**Usage:**<br>
<code>inertial_1.reset_rotation()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |


### is_calibrating

<code>is_calibrating</code> returns whether the Inertial Sensor is currently calibrating.

- <code>True</code> — The Inertial Sensor is calibrating.
- <code>False</code> — The Inertial Sensor is not calibrating.

**Usage:**<br>
<code>inertial_1.is_calibrating()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |


<!-- ```python
# Start calibration.
inertial_1.calibrate()
# Print that the Inertial Sensor is calibrating while
# waiting for it to finish calibrating.
while inertial_1.is_calibrating():
    brain.screen.clear()
    brain.screen.print("Inertial Sensor Calibrating")
    wait(50, MSEC)
``` -->

### changed

<code>changed</code> registers a function to be called whenever the Inertial Sensor's value changes.

**Usage:**<br>
<code>inertial_1.changed(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](/home/python/Logic/Functions.md) that executes when the Inertial Sensor's value changes. |
| <code>arg</code> | Optional. A tuple containing arguments to pass to the callback function. See [Using Functions with Parameters](/home/python/Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Value changed!!")

# Call my_function whenever inertial_1's value changes
inertial_1.changed(my_function)
```

### installed

<code>installed</code> checks if the Inertial Sensor is installed.

- <code>True</code> — The Inertial Sensor is installed.
- <code>False</code> — The Inertial Sensor is not installed.

**Usage:**<br>
<code>inertial_1.installed()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

## Motion

### acceleration

```{vexcode_new}
id: v5_sensing_inertial_acceleration
```

Acceleration is how quickly the sensor is speeding up or slowing down. <code>acceleration</code> returns the acceleration of the Inertial Sensor on the selected axis, from -4.0 G to 4.0 G, as a float.

A <code>G</code> is a unit used to measure acceleration. 1 G is about the acceleration you feel from gravity while sitting still.

The value can be positive or negative depending on the direction of acceleration on the selected axis. The axis options are <code>AxisType.XAXIS</code>, <code>AxisType.YAXIS</code>, and <code>AxisType.ZAXIS</code>.

**Usage:**<br>
<code>inertial_1.acceleration(type)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>type</code> | The axis to measure acceleration on:<ul><li><code>AxisType.XAXIS</code></li><li><code>AxisType.YAXIS</code></li><li><code>AxisType.ZAXIS</code></li></ul> |

```python
# Return the acceleration for the Z axis of the Inertial Sensor
zaccel = inertial_1.acceleration(AxisType.ZAXIS)
```

### collision

<code>collision</code> registers a function to be called whenever the Inertial Sensor detects a sudden impact or collision.

**Usage:**<br>
<code>inertial_1.collision(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](/home/python/Logic/Functions.md) that executes when a collision is detected. |
| <code>arg</code> | Optional. A tuple containing arguments to pass to the callback function. See [Using Functions with Parameters](/home/python/Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Collision!")

# Call my_function whenever a collision is detected
inertial_1.collision(my_function)
```

### set_turn_type

<code>set_turn_type</code> sets which turn direction returns positive heading values.

**Usage:**<br>
<code>inertial_1.set_turn_type(turntype)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>turntype</code> | The turn type to set:<ul><li><code>LEFT</code></li><li><code>RIGHT</code></li></ul> |

### get_turn_type

<code>get_turn_type</code> returns which turn direction returns positive heading values.

- <code>LEFT</code> — Left turns return positive heading values.
- <code>RIGHT</code> — Right turns return positive heading values.

**Usage:**<br>
<code>inertial_1.get_turn_type()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |


## Constructors

### Inertial
<code>Inertial</code> creates an Inertial Sensor.

**Usage:**<br>
<code>Inertial(port)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>port</code> | The Smart Port that the Inertial Sensor is connected to, from 1 to 21. |

```python
# Create a new object "inertial_1" with the Inertial class.
inertial_1 = Inertial(Ports.PORT1)
```