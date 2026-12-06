---
title: Drivetrain | VEX V5 - Python API
description: Explore the Python API reference for the Drivetrain in VEX V5. Find detailed descriptions for methods, parameters, and usage examples to code a drivetrain.
---


```{highlight} python
:linenothreshold: 5
```

# Drivetrain

```{contents}
:local: true
```

## Introduction

The VEX V5 robot uses a drivetrain to drive and turn. A drivetrain is made of motors and wheels that work together to move the robot.

A configured drivetrain can use an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), [Gyro Sensor](3-wire/gyro.md), or no sensor. When a sensor is used, the drivetrain uses it to help the robot move and turn precisely. At the start of each project, the drivetrain calibrates the sensor automatically. Keep the robot still during calibration, so the robot can move and turn correctly.

There are many ways to code the drivetrain. This page uses <code>drivetrain</code> as the example Drivetrain name. Replace it with your own configured name as needed.

Below is a list of all Drivetrain methods:

**Actions — Move and turn the robot.**
- [<code>drive</code>](#drive) — Moves the robot forward or reverse forever.
- [<code>drive_for</code>](#drive-for) — Moves the robot forward or reverse for a specific distance.
- [<code>turn</code>](#turn) — Turns the robot left or right forever.
- [<code>turn_for</code>](#turn-for) — Turns the robot left or right for a specific number of degrees.
- [<code>turn_to_heading</code>](#turn-to-heading) — Turns the robot to face a specific heading from -359 to 359 degrees. The robot will turn the shortest direction to reach the target heading.
- [<code>turn_to_rotation</code>](#turn-to-rotation) — Turns the robot to a specific rotation.
- [<code>stop</code>](#stop) — Stops the robot's movement.
- [<code>calibrate_drivetrain</code>](#calibrate-drivetrain) – Calibrates the sensor configured with the drivetrain.

**Mutators — Adjust drivetrain settings.**
- [<code>set_drive_velocity</code>](#set-drive-velocity) — Tells the robot how fast to drive.
- [<code>set_turn_velocity</code>](#set-turn-velocity) — Tells the robot how fast to turn.
- [<code>set_stopping</code>](#set-stopping) — Tells how the robot will stop moving: by braking, coasting, or holding.
- [<code>set_timeout</code>](#set-timeout) — Sets how many seconds the robot will try to finish a movement.
- [<code>set_heading</code>](#set-heading) — Changes the robot's current heading to a new heading.
- [<code>set_rotation</code>](#set-rotation) — Changes the robot's current rotation to a new rotation.
- [<code>set_turn_threshold</code>](#set-turn-threshold) – Tells how close the robot must get to a target angle before a turn is complete.
- [<code>set_turn_constant</code>](#set-turn-constant) – Changes how strongly the robot corrects its turns.
- [<code>set_turn_direction_reverse</code>](#set-turn-direction-reverse) – Changes whether the smart drivetrain's turn direction is reversed.

**Getters — Check drivetrain status.**
- [<code>is_done</code>](#is-done) — Returns whether the robot is finished moving, as a Boolean value.
- [<code>is_moving</code>](#is-moving) — Returns whether the robot is moving, as a Boolean value.
- [<code>heading</code>](#heading) — Returns the robot's current heading from 0 to 359.99 degrees.
- [<code>rotation</code>](#rotation) — Returns the robot's current rotation.
- [<code>velocity</code>](#velocity) — Returns how fast the robot is driving.
- [<code>current</code>](#current) — Returns how much electrical current the drivetrain is using.
- [<code>power</code>](#power) — Returns how quickly the drivetrain is using energy.
- [<code>torque</code>](#torque) — Returns how much torque the drivetrain is using.
- [<code>efficiency</code>](#efficiency) — Returns how efficiently the drivetrain is using power.
- [<code>temperature</code>](#temperature) — Returns how warm the drivetrain is.
- [<code>get_timeout</code>](#get-timeout) – Returns the current timeout setting.

**Constructors – Manually create and configure the drivetrain.**
- [<code>DriveTrain</code>](#drivetrain-1) – Creates a drivetrain **without** an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md).
- [<code>SmartDrive</code>](#smartdrive) – Creates a drivetrain configured with an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md).


## Actions

### drive

```{vexcode}
id: v5_drivetrain_drive
```

```{vexcode_new}
id: v5_drivetrain_drive
```

<code>drive</code> moves the robot forward or reverse forever. The robot will continue to move until it is given another action, like turning or stopping. For RPM or degrees per second, the limit is changed by the gear ratio of the drivetrain.

**Usage:**<br>
<code>drivetrain.drive(direction, velocity, units)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>direction</code> | The direction the robot moves: <code>FORWARD</code> or <code>REVERSE</code>. |
| <code>velocity</code> | Optional. The velocity to drive with from 0% to 100% when using <code>PERCENT</code>, from 0 to 600 rpm when using <code>RPM</code>, or from 0 to 3600 degrees per second when using <code>VelocityUnits.DPS</code>. This can be an <code>integer</code> or decimal (<code>float</code>). If no velocity is provided, the robot drives at the current drive velocity. |
| <code>units</code> | Optional. The velocity unit: <code>RPM</code> (rotations per minute, default), <code>PERCENT</code>, or <code>VelocityUnits.DPS</code> (degrees per second). |

```python
# Drive forward, then stop
drivetrain.drive(FORWARD)
wait(2, SECONDS)
drivetrain.stop()
```

```python
# Drive forward at 360 degrees per second
drivetrain.drive(FORWARD, 360.0, VelocityUnits.DPS)
```

### drive_for

```{vexcode}
id: v5_drivetrain_drive_for
```

```{vexcode_new}
id: v5_drivetrain_drive_for
```

<code>drive_for</code> moves the robot forward or reverse for a specific distance. The project will wait until the robot is done moving before the next line of code runs. For RPM or degrees per second, the limit is changed by the gear ratio of the drivetrain.

**Usage:**<br>
<code>drivetrain.drive_for(direction, distance, units, velocity, units_v, wait)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>direction</code> | The direction the robot moves: <code>FORWARD</code> or <code>REVERSE</code>. |
| <code>distance</code> | The distance the robot drives. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code> | Optional. The distance unit: <code>INCHES</code> (default) or <code>MM</code> (millimeters). |
| <code>velocity</code> | Optional. The velocity to drive with from 0% to 100% when using <code>PERCENT</code>, from 0 to 600 rpm when using <code>RPM</code>, or from 0 to 3600 degrees per second when using <code>VelocityUnits.DPS</code>. This can be an <code>integer</code> or decimal (<code>float</code>). If no velocity is provided, the robot drives at the current drive velocity. |
| <code>units_v</code> | Optional. The velocity unit: <code>RPM</code> (rotations per minute, default), <code>PERCENT</code>, or <code>VelocityUnits.DPS</code> (degrees per second). |
| <code>wait</code> | Optional. <code>wait=True</code> (default) makes the project wait until the robot is done moving before the next line of code runs. <code>wait=False</code> makes the next line of code run right away. |

```python
# Drive forwards and backwards
drivetrain.drive_for(FORWARD, 5)
wait(1, SECONDS)
drivetrain.drive_for(REVERSE, 5)
```

### turn

```{vexcode}
id: v5_drivetrain_turn
```

```{vexcode_new}
id: v5_drivetrain_turn
```

<code>turn</code> turns the robot left or right forever. The robot will continue to turn until it is given another action, like driving or stopping. For RPM or degrees per second, the limit is changed by the gear ratio of the drivetrain.

**Usage:**<br>
<code>drivetrain.turn(direction, velocity, units)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>direction</code> | The direction the robot turns: <code>LEFT</code> or <code>RIGHT</code>. |
| <code>velocity</code> | Optional. The velocity to turn with from 0% to 100% when using <code>PERCENT</code>, from 0 to 600 rpm when using <code>RPM</code>, or from 0 to 3600 degrees per second when using <code>VelocityUnits.DPS</code>. This can be an <code>integer</code> or decimal (<code>float</code>). If no velocity is provided, the robot turns at the current turn velocity. |
| <code>units</code> | Optional. The velocity unit: <code>RPM</code> (rotations per minute, default), <code>PERCENT</code>, or <code>VelocityUnits.DPS</code> (degrees per second). |

```python
# Turn right, then stop
drivetrain.turn(RIGHT)
wait(2, SECONDS)
drivetrain.stop()
```

### turn_for

```{vexcode}
id: v5_drivetrain_turn_for
```

```{vexcode_new}
id: v5_drivetrain_turn_for
```

<code>turn_for</code> turns the robot left or right for a specific number of degrees. The turn is relative to the current position of the robot. The project will wait until the robot is done turning before the next line of code runs. For RPM or degrees per second, the limit is changed by the gear ratio of the drivetrain.

**Usage:**<br>
<code>drivetrain.turn_for(direction, angle, units, velocity, units_v, wait)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>direction</code> | The direction the robot turns: <code>LEFT</code> or <code>RIGHT</code>. |
| <code>angle</code> | The number of degrees the robot turns. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code> | Optional. The turn unit: <code>DEGREES</code> (default) or <code>TURNS</code>. One turn is equal to 360 degrees. |
| <code>velocity</code> | Optional. The velocity to turn with from 0% to 100% when using <code>PERCENT</code>, from 0 to 600 rpm when using <code>RPM</code>, or from 0 to 3600 degrees per second when using <code>VelocityUnits.DPS</code>. This can be an <code>integer</code> or decimal (<code>float</code>). If no velocity is provided, the robot turns at the current turn velocity. |
| <code>units_v</code> | Optional. The velocity unit: <code>RPM</code> (rotations per minute, default), <code>PERCENT</code>, or <code>VelocityUnits.DPS</code> (degrees per second). |
| <code>wait</code> | Optional. <code>wait=True</code> (default) makes the project wait until the robot is done turning before the next line of code runs. <code>wait=False</code> makes the next line of code run right away. |


```python
# Turn left, then turn around to the right
drivetrain.turn_for(LEFT, 90)
drivetrain.turn_for(RIGHT, 180)
```

### turn_to_heading

```{vexcode}
id: v5_drivetrain_turn_to_heading
```

```{vexcode_new}
id: v5_drivetrain_turn_to_heading
```

A heading is the direction the robot is facing, measured in degrees. <code>turn_to_heading</code> turns the robot to face a specific heading from -359 to 359 degrees. The robot will turn the shortest direction to reach the target heading.

The robot's starting heading is 0 degrees.

The project will wait until the robot is done turning before the next line of code runs.

**Note:** This function is only available if the drivetrain is configured with an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md) in the Devices window.

**Usage:**<br>
<code>drivetrain.turn_to_heading(angle, units, velocity, units_v, wait)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>angle</code> | The direction the robot should face, in degrees. This can be an <code>integer</code> or decimal (<code>float</code>) from -359 to 359. |
| <code>units</code> | Optional. The heading unit: <code>DEGREES</code> (default). |
| <code>velocity</code> | Optional. The velocity to turn with from 0% to 100% when using <code>PERCENT</code>, from 0 to 600 rpm when using <code>RPM</code>, or from 0 to 3600 degrees per second when using <code>VelocityUnits.DPS</code>. This can be an <code>integer</code> or decimal (<code>float</code>). If no velocity is provided, the robot turns at the current turn velocity. |
| <code>units_v</code> | Optional. The velocity unit: <code>RPM</code> (rotations per minute, default), <code>PERCENT</code>, or <code>VelocityUnits.DPS</code> (degrees per second). |
| <code>wait</code> | Optional. <code>wait=True</code> (default) makes the project wait until the robot is done turning before the next line of code runs. <code>wait=False</code> makes the next line of code run right away. |

```python
# Turn to face the cardinal directions
drivetrain.turn_to_heading(90, DEGREES)
wait(1, SECONDS)
drivetrain.turn_to_heading(180, DEGREES)
wait(1, SECONDS)
drivetrain.turn_to_heading(270, DEGREES)
wait(1, SECONDS)
drivetrain.turn_to_heading(0, DEGREES)
```

```python
# Turn twice slowly
drivetrain.turn_to_heading(90, DEGREES, 20, PERCENT)
wait(1, SECONDS)
drivetrain.turn_to_heading(180, DEGREES, 20, PERCENT)
```

### turn_to_rotation

```{vexcode}
id: v5_drivetrain_turn_to_rotation
```

```{vexcode_new}
id: v5_drivetrain_turn_to_rotation
```

<code>turn_to_rotation</code> turns the robot to a specific rotation.

Rotation is how much the robot has turned, measured in degrees. At the beginning of a project, the rotation value is set to 0 degrees. Rotation can also be set using the [<code>set_rotation</code>](#set-rotation) method.

Rotation values are absolute. This means the direction of the turn depends on the robot's current rotation. Turning right increases the rotation, and turning left decreases the rotation.

For example, if the robot starts at 0 degrees and you turn to a rotation of 720 degrees, it will turn right twice. If you then turn to a rotation of 360 degrees, it will turn left once, because 360 is less than 720.

The project will wait until the robot is done turning before the next line of code runs.

**Note:** This method is only available if the drivetrain is configured with an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md) in the Devices window.

**Usage:**<br>
<code>drivetrain.turn_to_rotation(angle, units, velocity, units_v, wait)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>angle</code> | The rotation value, in degrees or turns, that the robot will turn to. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code> | Optional. The rotation unit: <code>DEGREES</code> (default) or <code>TURNS</code>. One turn is equal to 360 degrees. |
| <code>velocity</code> | Optional. The velocity to turn with from 0% to 100% when using <code>PERCENT</code>, from 0 to 600 rpm when using <code>RPM</code>, or from 0 to 3600 degrees per second when using <code>VelocityUnits.DPS</code>. This can be an <code>integer</code> or decimal (<code>float</code>). If no velocity is provided, the robot turns at the current turn velocity. |
| <code>units_v</code> | Optional. The velocity unit: <code>RPM</code> (rotations per minute, default), <code>PERCENT</code>, or <code>VelocityUnits.DPS</code> (degrees per second). |
| <code>wait</code> | Optional. <code>wait=True</code> (default) makes the project wait until the robot is done turning before the next line of code runs. <code>wait=False</code> makes the next line of code run right away. |

```python
# Turn left, then spin in a circle clockwise and face right
drivetrain.turn_to_rotation(-90, DEGREES)
wait(1, SECONDS)
drivetrain.turn_to_rotation(450, DEGREES)
```

```python
# Turn left then slowly spin in a circle clockwise
drivetrain.turn_to_rotation(-90, DEGREES)
wait(1, SECONDS)
drivetrain.turn_to_rotation(450, DEGREES, 20, PERCENT)
```

### stop

```{vexcode}
id: v5_drivetrain_stop
```

```{vexcode_new}
id: v5_drivetrain_stop
```

<code>stop</code> stops the robot's movement.

**Usage:**<br>
<code>drivetrain.stop(mode)</code>

| Parameters | Description |
| :--------: | :---------------------------- |
| <code>mode</code> | Optional. How the robot will stop: <code>BRAKE</code> (default), <code>COAST</code>, or <code>HOLD</code>.<ul><li><code>BRAKE</code> — Stops immediately.</li><li><code>COAST</code> — Slows to a stop.</li><li><code>HOLD</code> — Stops immediately and holds the wheels' position.</li></ul> |

```python
# Drive forward, then stop
drivetrain.drive(FORWARD)
wait(2, SECONDS)
drivetrain.stop()
```

### calibrate_drivetrain

```{vexcode}
id: v5_drivetrain_calibrate
```

```{vexcode_new}
id: v5_drivetrain_calibrate
```

<code>calibrate_drivetrain</code> is a built-in function that calibrates the drivetrain's configured [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md).

Calibration helps the sensor measure movement correctly. Keep the robot still for about 2 seconds during calibration. If the robot moves during calibration, the sensor may not measure movement correctly.

The project will wait until calibration is done before the next line of code runs.

**Note:** This function is only available if the drivetrain is configured with an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md) in the Devices window.

**Usage:**<br>
<code>calibrate_drivetrain()</code>

| Parameters | Description |
| :--------: | :---------- |
|           | This function has no parameters. |

## Mutators

### set_drive_velocity

```{vexcode}
id: v5_drivetrain_set_drive_velocity
```

```{vexcode_new}
id: v5_drivetrain_set_drive_velocity
```

<code>set_drive_velocity</code> tells the robot how fast to drive. A higher percentage makes the robot drive faster and a lower percentage makes the robot drive slower. For RPM or degrees per second, the limit is changed by the gear ratio of the drivetrain.

Every project begins with the robot driving at 50% velocity by default.

**Note:** A higher velocity makes the robot drive faster, but it may be less precise. A lower velocity makes the robot drive slower, but it can be more precise.

**Usage:**<br>
<code>drivetrain.set_drive_velocity(velocity, units)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>velocity</code> | The velocity to drive with from 0% to 100% when using <code>PERCENT</code>, from 0 to 600 rpm when using <code>RPM</code>, or from 0 to 3600 degrees per second when using <code>VelocityUnits.DPS</code>. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code>     | Optional. The velocity unit: <code>RPM</code> (rotations per minute, default), <code>PERCENT</code>, or <code>VelocityUnits.DPS</code> (degrees per second). |

```python
# Drive forward at the default velocity
drivetrain.drive_for(FORWARD, 100, MM)
wait(1, SECONDS)

# Drive slower
drivetrain.set_drive_velocity(20, PERCENT)
drivetrain.drive_for(FORWARD, 100, MM)
wait(1, SECONDS)

# Drive faster
drivetrain.set_drive_velocity(100, PERCENT)
drivetrain.drive_for(FORWARD, 100, MM)
wait(1, SECONDS)
```

### set_turn_velocity

```{vexcode}
id: v5_drivetrain_set_turn_velocity
```

```{vexcode_new}
id: v5_drivetrain_set_turn_velocity
```

<code>set_turn_velocity</code> tells the robot how fast to turn. A higher percentage makes the robot turn faster and a lower percentage makes the robot turn slower. For RPM or degrees per second, the limit is changed by the gear ratio of the drivetrain.

Every project begins with the robot turning at 50% velocity by default.

**Note:** A higher velocity makes the robot turn faster, but it may be less precise. A lower velocity makes the robot turn slower, but it can be more precise.

**Usage:**<br>
<code>drivetrain.set_turn_velocity(velocity, units)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>velocity</code> | The velocity to turn with from 0% to 100% when using <code>PERCENT</code>, from 0 to 600 rpm when using <code>RPM</code>, or from 0 to 3600 degrees per second when using <code>VelocityUnits.DPS</code>. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code>     | Optional. The velocity unit: <code>RPM</code> (rotations per minute, default), <code>PERCENT</code>, or <code>VelocityUnits.DPS</code> (degrees per second). |

```python
# Turn at the default velocity
drivetrain.turn_for(RIGHT, 100)
wait(1, SECONDS)

# Turn slower
drivetrain.set_turn_velocity(20, PERCENT)
drivetrain.turn_for(RIGHT, 100)
wait(1, SECONDS)

# Turn faster
drivetrain.set_turn_velocity(100, PERCENT)
drivetrain.turn_for(RIGHT, 100)
wait(1, SECONDS)
```

### set_stopping

```{vexcode}
id: v5_drivetrain_set_drive_stopping
```

```{vexcode_new}
id: v5_drivetrain_set_stopping
```

<code>set_stopping</code> sets how the robot will stop moving: by braking, coasting, or holding.

**Usage:**<br>
<code>drivetrain.set_stopping(mode)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>mode</code> | How the robot will stop:<ul><li><code>BRAKE</code> — Stops immediately.</li><li><code>COAST</code> — Slows to a stop.</li><li><code>HOLD</code> — Stops immediately and holds the wheels' position.</li></ul> |

If this method is not used, the robot will use <code>BRAKE</code> when stopping.

### set_timeout

```{vexcode}
id: v5_drivetrain_set_drive_timeout
```

```{vexcode_new}
id: v5_drivetrain_set_timeout
```

<code>set_timeout</code> sets how many seconds the robot will try to finish a movement. If the robot cannot finish in that time, it will stop trying and move on to the next line of code. This keeps the robot from getting stuck on a movement.

**Usage:**<br>
<code>drivetrain.set_timeout(value, units)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>value</code> | The amount of time the robot can try to finish a movement. This can be a positive <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code> | Optional. The unit of time: <code>MSEC</code> (milliseconds, default) or <code>SECONDS</code>. |

### set_heading

```{vexcode}
id: v5_drivetrain_set_drive_heading
```

```{vexcode_new}
id: v5_drivetrain_set_heading
```

A heading is the direction the robot is facing, measured in degrees. <code>set_heading</code> changes the robot's current heading to a new heading value.

For example, if the robot has turned to face right, setting the heading to 0 degrees makes that right-facing position the new 0 degrees. Then the robot can turn to other positions based on that new heading.

**Note:** This method is only available if the drivetrain is configured with an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md) in the Devices window.

**Usage:**<br>
<code>drivetrain.set_heading(heading, units)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>heading</code> | The heading value, in degrees or turns, to set for the robot. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code>  | Optional. The heading unit: <code>DEGREES</code> (default) or <code>TURNS</code>. One turn is equal to 360 degrees. |

```python
# Face the new 0 degrees
drivetrain.set_heading(90, DEGREES)
drivetrain.turn_to_heading(0, DEGREES)
```

### set_rotation

```{vexcode}
id: v5_drivetrain_set_drive_rotation
```

```{vexcode_new}
id: v5_drivetrain_set_rotation
```

Rotation is how much the robot has turned, measured in degrees. At the beginning of a project, the rotation value is set to 0 degrees. <code>set_rotation</code> changes the robot's current rotation to a new value.

For example, if the robot has made two full turns to the right, its rotation value will be 720 degrees. Setting the rotation to 0 degrees will reset that rotation from 720 to 0 degrees. Then the robot can turn to rotations based on that new value.

**Note:** This method is only available if the drivetrain is configured with an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md) in the Devices window.

**Usage:**<br>
<code>drivetrain.set_rotation(rotation, units)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>rotation</code> | The rotation value, in degrees or turns, to set for the robot. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code> | Optional. The rotation unit: <code>DEGREES</code> (default) or <code>TURNS</code>. One turn is equal to 360 degrees. |

```python
# Spin counterclockwise two times
drivetrain.set_rotation(720, DEGREES)
drivetrain.turn_to_rotation(0, DEGREES)
```

### set_turn_threshold

<code>set_turn_threshold</code> sets how close the robot must get to a target angle before a turn is complete.

A smaller threshold can make turns more precise, but the robot may take longer to finish turning. A larger threshold can make turns finish sooner, but they may be less precise.

**Note:** This method is only available if the drivetrain is configured with an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md) in the Devices window.

**Usage:**<br>
<code>drivetrain.set_turn_threshold(value)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>value</code> | The turn threshold, in degrees. This can be an <code>integer</code> or decimal (<code>float</code>). The default turn threshold is 1 degree. |


### set_turn_constant

<code>set_turn_constant</code> changes how strongly the robot corrects its turns.

A higher value makes the robot correct turns more strongly. A lower value makes the robot correct turns more gently. The default value is 1.0.

**Note:** This method is only available if the drivetrain is configured with an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md) in the Devices window.

**Usage:**<br>
<code>drivetrain.set_turn_constant(value)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>value</code> | The turn constant. This can be a decimal (<code>float</code>) from 0.1 to 4.0. The default is 1.0. |

### set_turn_direction_reverse

<code>set_turn_direction_reverse</code> changes whether the smart drivetrain's turn direction is reversed.

This can be used if the drivetrain turns the opposite direction than expected after being manually configured in code. This method works the same as setting the <code>reverse</code> parameter to <code>True</code> when constructing a <code>SmartDrive</code>.

**Note:** This method is only available if the drivetrain is configured with an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md) in the Devices window.

**Usage:**<br>
<code>drivetrain.set_turn_direction_reverse(value)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>value</code> | Whether to reverse the smart drivetrain's turn direction: <code>True</code> reverses the turn direction, and <code>False</code> uses the default turn direction. |

## Getters

### is_done

```{vexcode}
id: v5_drivetrain_is_done
```

```{vexcode_new}
id: v5_drivetrain_is_done
```

<code>is_done</code> returns whether the robot is finished moving, as a Boolean value. This can be used to control the timing of other behaviors based on the robot's movement.

- <code>True</code> — The robot is finished moving.
- <code>False</code> — The robot is still moving.

This method works together with the following Drivetrain methods that have the <code>wait</code> parameter: [<code>drive_for</code>](#drive-for), [<code>turn_for</code>](#turn-for), [<code>turn_to_heading</code>](#turn-to-heading), and [<code>turn_to_rotation</code>](#turn-to-rotation).

**Usage:**<br>
<code>drivetrain.is_done()</code>

| Parameters | Description |
| :--------: | :---------- |
|           | This method has no parameters. |

### is_moving

```{vexcode}
id: v5_drivetrain_is_moving
```

```{vexcode_new}
id: v5_drivetrain_is_moving
```

<code>is_moving</code> returns whether the robot is moving, as a Boolean value. This can be used to control the timing of other behaviors based on the robot's movement.

- <code>True</code> — The robot is moving.
- <code>False</code> — The robot is not moving.

**Usage:**<br>

<code>drivetrain.is_moving()</code>

| Parameters | Description |
| :--------: | :---------- |
|           | This method has no parameters. |

### heading

```{vexcode}
id: v5_drivetrain_heading
```

```{vexcode_new}
id: v5_drivetrain_heading
```

A heading is the direction the robot is facing, measured in degrees. <code>heading</code> returns the robot's current heading from 0 to 359.99 degrees.

The robot's starting heading is 0 degrees.

**Note:** This method is only available if the drivetrain is configured with an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md) in the Devices window.

**Usage:**<br>
<code>drivetrain.heading(units)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>units</code> | Optional. The unit to return heading in: <code>DEGREES</code> (default) or <code>TURNS</code>. One turn is equal to 360 degrees. |

```python
# Display the heading after turning
drivetrain.turn_for(RIGHT, 450, DEGREES)
brain.screen.print("Heading: ")
brain.screen.print(drivetrain.heading())
```

### rotation

```{vexcode}
id: v5_drivetrain_rotation
```

```{vexcode_new}
id: v5_drivetrain_rotation
```

Rotation is how much the robot has turned, measured in degrees. At the beginning of a project, the rotation value is set to 0 degrees. <code>rotation</code> returns the robot's current rotation.

Turning right increases the rotation, and turning left decreases the rotation. For example, making two full turns to the right will return a rotation of 720 degrees.

**Note:** This method is only available if the drivetrain is configured with an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md) in the Devices window.

**Usage:**<br>
<code>drivetrain.rotation(units)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>units</code> | Optional. The unit to return rotation in: <code>DEGREES</code> (default) or <code>TURNS</code>. One turn is equal to 360 degrees. |

```python
# Display the rotation after turning
drivetrain.turn_for(RIGHT, 450, DEGREES)
brain.screen.print("Rotation: ")
brain.screen.print(drivetrain.rotation())
```

### velocity

```{vexcode}
id: v5_drivetrain_velocity
```

```{vexcode_new}
id: v5_drivetrain_velocity
```

<code>velocity</code> returns how fast the robot is driving.

It can return velocity as a percentage from -100% to 100%, in <code>RPM</code>, or in <code>VelocityUnits.DPS</code> (degrees per second). A positive value means the robot is driving forward. A negative value means the robot is driving in reverse.

**Usage:**<br>
<code>drivetrain.velocity(units)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>units</code> | Optional. The velocity unit: <code>RPM</code> (rotations per minute, default), <code>PERCENT</code>, or <code>VelocityUnits.DPS</code> (degrees per second). |


### current

```{vexcode}
id: v5_drivetrain_current
```

```{vexcode_new}
id: v5_drivetrain_current
```

<code>current</code> returns how much electrical current the drivetrain is using, measured in amps (amperes). Current is the amount of electricity flowing through the drivetrain.

A higher current value means the drivetrain is using more electrical current. This can happen when the robot is pushing against an object or trying to move when it is stuck.

This can be used to check if the drivetrain is struggling during a movement. If current stays high, the drivetrain may get warmer or use power less efficiently.

**Usage:**<br>
<code>drivetrain.current(units)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>units</code> | Optional. The unit to return current in: <code>CurrentUnits.AMP</code> (amps, default). |

### power

```{vexcode}
id: v5_drivetrain_power
```

```{vexcode_new}
id: v5_drivetrain_power
```

<code>power</code> returns how much power the drivetrain is using, measured in watts. Power shows how quickly the drivetrain is using energy.

A higher power value means the drivetrain is using energy faster. This can happen when the robot is pushing against an object or trying to move when it is stuck.

This can be used to compare movements or check if the drivetrain is struggling. If power stays high, the drivetrain may get warmer or use energy less efficiently.

**Usage:**<br>
<code>drivetrain.power()</code>

| Parameters | Description |
| :--------: | :---------- |
|           | This method has no parameters. |

### torque

```{vexcode}
id: v5_drivetrain_torque
```

```{vexcode_new}
id: v5_drivetrain_torque
```

Torque shows how hard the drivetrain can push or pull while the wheels spin.

<code>torque</code> returns how much torque the drivetrain is using, measured in Newton-meters (Nm) or inch-pounds (InLb).

A higher torque value means the drivetrain is pushing or pulling harder. This can happen when the robot is pushing against an object or trying to move when it is stuck.

This can be used to check if the drivetrain is struggling or to compare how much push different movements need.

**Usage:**<br>
<code>drivetrain.torque(units)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>units</code> | Optional. The unit to return torque in: <code>TorqueUnits.NM</code> (newton meters, default) or <code>TorqueUnits.INLB</code> (inch pounds). |

### efficiency

```{vexcode}
id: v5_drivetrain_efficiency
```

```{vexcode_new}
id: v5_drivetrain_efficiency
```

<code>efficiency</code> returns how efficiently the drivetrain is using power, as a percentage from 0% to 100%.

Efficiency shows how much of the drivetrain's power is being used for movement. A higher efficiency value means more of the drivetrain's power is being used to move. A lower efficiency value can happen when the drivetrain is working hard but not moving much, like when the robot is stuck or pushing against an object.

This can be used to compare movements or check if the drivetrain is wasting power instead of using it for movement.

**Usage:**<br>
<code>drivetrain.efficiency()</code>

| Parameters | Description |
| :--------: | :---------- |
|           | This method has no parameters. |

### temperature

```{vexcode}
id: v5_drivetrain_temperature
```

```{vexcode_new}
id: v5_drivetrain_temperature
```

<code>temperature</code> returns the average temperature of the drivetrain in the selected temperature unit.

Temperature shows how warm the drivetrain motors are. A higher temperature means the motors are getting warmer while they work. The motors should stay below 55°C to keep working at full performance.

If the motors get too hot, they will lower their maximum current to protect themselves. At 70°C, the motors will stop running until they cool down.

This can be used to check if the drivetrain is getting too hot during repeated movements, long runs, or when it is pushing against an object.

**Usage:**<br>
<code>drivetrain.temperature(units)</code>

| Parameters | Description |
| :--------: | :---------- |
| <code>units</code> | Optional. The unit to return temperature in: <code>TemperatureUnits.CELSIUS</code> (default) or <code>TemperatureUnits.FAHRENHEIT</code>. |

### get_timeout

<code>get_timeout</code> returns the currently set [timeout](#set-timeout) in milliseconds.

**Usage:**<br>
<code>drivetrain.get_timeout()</code>

| Parameters | Description |
| :--------: | :---------- |
|           | This method has no parameters. |

## Constructors

Constructors are used to manually create <code>DriveTrain</code> and <code>SmartDrive</code> objects, which are necessary for configuring a drivetrain outside of VEXcode.

At least two [<code>Motor</code>](Motion/motor_and_motor_group.md#motor) or [<code>MotorGroup</code>](Motion/motor_and_motor_group.md#motorgroup) objects must be created before creating a drivetrain.

### DriveTrain

<code>DriveTrain</code> creates a drivetrain **without** an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md).

**Usage:**<br>
<code>DriveTrain(lm, rm, wheelTravel, trackWidth, wheelBase, units, externalGearRatio)</code>

| Parameter | Description |
| :--------: | :---------- |
| <code>lm</code> | The left [motor](Motion/motor_and_motor_group.md#motor) or [motor group](Motion/motor_and_motor_group.md#motorgroup). |
| <code>rm</code> | The right [motor](Motion/motor_and_motor_group.md#motor) or [motor group](Motion/motor_and_motor_group.md#motorgroup). |
| <code>wheelTravel</code> | Optional. The circumference of the drivetrain wheels. The default is 300 millimeters. |
| <code>trackWidth</code> | Optional. The width between the left and right wheels. The default is 320 millimeters. |
| <code>wheelBase</code> | Optional. The distance between the front and back wheels. The default is 320 millimeters. |
| <code>units</code> | Optional. The unit for <code>wheelTravel</code>, <code>trackWidth</code>, and <code>wheelBase</code>: <code>MM</code> (millimeters, default), <code>INCHES</code>, or <code>DistanceUnits.CM</code> (centimeters). |
| <code>externalGearRatio</code> | Optional. The gear ratio used to adjust drive distances if gears are used. This can be an <code>integer</code> or decimal (<code>float</code>). The default is 1.0. |

```python
# Create the Motors
left_motor = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
right_motor = Motor(Ports.PORT2, GearSetting.RATIO_18_1, True)

# Create a drivetrain with default values
drivetrain = DriveTrain(left_motor, right_motor)
```

```python
# Create the motors
left_motor = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
right_motor = Motor(Ports.PORT2, GearSetting.RATIO_18_1, True)

"""
Create a drivetrain with the following values:
- wheelTravel = 319.19
- trackWidth = 295
- wheelBase = 40
- units = MM (Millimeters)
- externalGearRatio - 1
"""
drivetrain = DriveTrain(left_motor, right_motor, 319.19, 295, 40, MM, 1)
```

### SmartDrive

<code>SmartDrive</code> creates a drivetrain configured with an [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md).

**Usage:**<br>
<code>SmartDrive(lm, rm, g, wheelTravel, trackWidth, wheelBase, units, externalGearRatio)</code>

| Parameter | Description |
| :--------: | :---------- |
| <code>lm</code> | The left [motor](Motion/motor_and_motor_group.md#motor) or [motor group](Motion/motor_and_motor_group.md#motorgroup). |
| <code>rm</code> | The right [motor](Motion/motor_and_motor_group.md#motor) or [motor group](Motion/motor_and_motor_group.md#motorgroup). |
| <code>g</code> | The [Inertial Sensor](Inertial.md), [GPS Sensor](Sensing/gps-sensor.md), or [Gyro Sensor](3-wire/gyro.md) used by the drivetrain. |
| <code>wheelTravel</code> | Optional. The circumference of the drivetrain wheels. The default is 300 millimeters. |
| <code>trackWidth</code> | Optional. The width between the left and right wheels. The default is 320 millimeters. |
| <code>wheelBase</code> | Optional. The distance between the front and back wheels. The default is 320 millimeters. |
| <code>units</code> | Optional. The unit for <code>wheelTravel</code>, <code>trackWidth</code>, and <code>wheelBase</code>: <code>MM</code> (millimeters, default), <code>INCHES</code>, or <code>DistanceUnits.CM</code> (centimeters). |
| <code>externalGearRatio</code> | Optional. The gear ratio used to adjust drive distances if gears are used. This can be an <code>integer</code> or decimal (<code>float</code>). The default is 1.0. |

```python
# Create the Motors
left_motor = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
right_motor = Motor(Ports.PORT2, GearSetting.RATIO_18_1, True)

# Create a Gyro Sensor in Port A
gyro_a = Gyro(brain.three_wire_port.a)


# Create a drivetrain with default values
drivetrain = SmartDrive(left_motor, right_motor, gyro_a)
```

```python
# Create the Motors
left_motor = Motor(Ports.PORT1, GearSetting.RATIO_18_1, False)
right_motor = Motor(Ports.PORT2, GearSetting.RATIO_18_1, True)

# Create a Gyro Sensor in Port A
gyro_a = Gyro(brain.three_wire_port.a)

"""
Create a drivetrain with the following values:
- wheelTravel = 319.19
- trackWidth = 295
- wheelBase = 40
- units = MM (Millimeters)
- externalGearRatio - 1
"""
drivetrain = SmartDrive(left_motor, right_motor, gyro_a, 319.19, 295, 40, MM, 1)
```