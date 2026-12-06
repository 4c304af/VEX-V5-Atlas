---
title: Rotation Sensor | VEX V5 - Python API
description: Explore the Blocks API reference for the Rotation Sensor used in VEXcode with VEX V5. Find detailed descriptions for its methods, parameters, and usages.
---


```{highlight} python
:linenothreshold: 5
```

# Rotation Sensor

```{contents}
:local: true
```

## Introduction

The **Rotation Sensor** measures the rotation of a shaft. It can be used anywhere on a robot where a shaft is rotating, even if that shaft is not connected directly to a motor.

A motor has a built-in encoder that can track its own rotation. The Rotation Sensor works like an external encoder that can track the rotation of a separate shaft.

The Rotation Sensor can return the shaft’s angle, position, and velocity. Angle is the shaft’s absolute position from 0 to 359.99 degrees. It does not reset when a project starts or when the robot is powered off. Position tracks how many degrees or turns the shaft has rotated forward or reverse during a project, and it can be reset as needed.

The Rotation Sensor is compatible with 1/8 inch and 1/4 inch standard VEX shafts.

![The VEX V5 Rotation Sensor.](/_static/img/sensing/rotation-sensor.png)

This page uses <code>rotation_sensor</code> as the example Rotation Sensor name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>set_position</code>](#set-position) — Sets the Rotation Sensor's current position to a specific value.
- [<code>angle</code>](#angle) — Returns the shaft's current angle from 0 to 359.99 degrees.
- [<code>position</code>](#position) — Returns how far the shaft has rotated in degrees or turns.
- [<code>velocity</code>](#velocity) — Returns how fast the shaft is rotating.
- [<code>reset_position</code>](#reset-position) — Resets the Rotation Sensor's current position to 0.
- [<code>set_reversed</code>](#set-reversed) — Sets whether the Rotation Sensor's output is reversed.
- [<code>changed</code>](#changed) — Registers a function to run whenever the Rotation Sensor's value changes.


**Constructor — Manually initialize a Rotation Sensor.**
- [<code>Rotation</code>](#rotation) — Creates a Rotation Sensor.

## set_position

```{vexcode}
id: v5_sensing_rotation_set_position
```

```{vexcode_new}
id: v5_sensing_rotation_set_position
```

<code>set_position</code> sets the Rotation Sensor's current position to a value.

Position is how far the shaft has rotated during a project. Setting the position changes the current position value without moving the shaft.

**Usage:**<br>
<code>rotation_sensor.set_position(position, units)</code>

| Parameters | Description |
|:-|--|
| <code>position</code> | The position value to assign to the Rotation Sensor. This can be an integer or a decimal. |
| <code>units</code> | Optional. The position unit: <code>DEGREES</code> (default) or <code>TURNS</code>. |

```python
# Set the Rotation Sensor to 2.5 Turns
rotation_sensor.set_position(2.5, TURNS)
```

## angle

```{vexcode}
id: v5_sensing_rotation_angle
```

```{vexcode_new}
id: v5_sensing_rotation_angle
```

<code>angle</code> returns the shaft's current angle as a float.

Angle reports the shaft's absolute position within one rotation, from 0 to 359.99 degrees. It does not reset when a project starts or when the robot is powered off.

**Usage:**<br>
<code>rotation_sensor.angle(units)</code>

| Parameters | Description |
|:-|--|
| <code>units</code> | Optional. The angle unit: <code>DEGREES</code> (default) or <code>TURNS</code>. |

## position

```{vexcode}
id: v5_sensing_rotation_position
```

```{vexcode_new}
id: v5_sensing_rotation_position
```

<code>position</code> returns how far the shaft has rotated.

Unlike angle, position can increase past 359.99 degrees or decrease below 0 degrees. Position tracks how far the shaft rotates forward or reverse during a project and can be reset as needed.

**Usage:**<br>
<code>rotation_sensor.position(units)</code>

| Parameters | Description |
|:-|--|
| <code>units</code> | Optional. The position unit: <code>DEGREES</code> (default) or <code>TURNS</code>. |

## velocity

```{vexcode}
id: v5_sensing_rotation_velocity
```

```{vexcode_new}
id: v5_sensing_rotation_velocity
```

<code>velocity</code> returns how fast the shaft is rotating.

**Usage:**<br>
<code>rotation_sensor.velocity(units)</code>

| Parameters | Description |
|:-|--|
| <code>units</code> | The velocity unit: <code>VelocityUnits.RPM</code> (revolutions per minute) or <code>VelocityUnits.DPS</code> (degrees per second). |

## reset_position

<code>reset_position</code> resets the Rotation Sensor's current position to 0.

**Usage:**<br>
<code>rotation_sensor.reset_position()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## set_reversed

<code>set_reversed</code> sets whether the Rotation Sensor's output is reversed.

When reversed, positive values become negative and negative values become positive. This method works the same as setting the <code>reverse</code> parameter to <code>True</code> when using the [<code>Rotation</code> constructor](#rotation).

**Usage:**<br>
<code>rotation_sensor.set_reversed(value)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>value</code> | Whether to reverse the Rotation Sensor output: <code>True</code> or <code>False</code>. |

## changed

<code>changed</code> registers a function to be called whenever the Rotation Sensor's value changes.

**Usage:**<br>
<code>rotation_sensor.changed(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that runs when the Rotation Sensor's value changes. |
| <code>arg</code> | Optional. A tuple containing arguments to pass to the callback function. See [Using Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|

```python
def my_function():
  brain.screen.print("Rotated!")

# Call my_function whenever rotation_sensor's value changes
rotation_sensor.changed(my_function)
```

## Constructor

Constructors are used to manually create <code>Rotation</code> objects, such as when configuring a Rotation Sensor outside of VEXcode.

### Rotation

<code>Rotation</code> creates a Rotation Sensor object.

**Usage:**<br>
<code>Rotation(smartport)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>smartport</code> | The Smart Port that the Rotation Sensor is connected to, written as <code>Ports.PORTx</code>, where <code>x</code> is the port number. |
| <code>reverse</code> | Optional. Whether to reverse the Rotation Sensor output: <code>True</code> or <code>False</code> (default). |

```python
# Create an inverted Rotation Sensor in Port 10
rotation_sensor = Rotation(Ports.PORT10, True)
```