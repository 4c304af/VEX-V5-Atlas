---
title: Motor and Motor Group | VEX V5 - Python API
description: Explore the Python API reference for motors and motor groups in VEXcode V5. Find detailed descriptions for methods, parameters, and usage examples to code a motor or motor group.
---

```{highlight} python
:linenothreshold: 5
```

# Motor and Motor Group

```{contents}
:local: true
```

## Introduction

Motors and motor groups control how parts of a robot move. A <code>Motor</code> controls one configured Smart Motor, while a <code>MotorGroup</code> controls multiple configured Smart Motors together so they move in tandem. Motors and motor groups can be used to raise an arm, turn a claw, spin a wheel, or move another part of a build. Two or four motors can work together as a [drivetrain](../Drivetrain.md) to move and turn the whole robot.

Each motor or motor group is configured in the Devices window. Depending on the build, motor and motor group names can change. This page uses <code>motor_1</code> and <code>motor_group_1</code> as example names. Replace them with your own configured names as needed.

```{image} /_static/img/motion/v5-forward.png
:alt: A VEX V5 Motor showing the forward direction indicated by a plus sign and an arrow indicating it is rotating left, or counterclockwise.
:class: w-25
```

```{image} /_static/img/motion/v5-reversed.png
:alt: A VEX V5 Motor showing the reverse direction indicated by a minus sign and an arrow indicating it is rotating right, or clockwise.
:class: w-25
```

By default, <code>FORWARD</code> spins a motor counterclockwise, and <code>REVERSE</code> spins a motor clockwise. If a motor is set to reverse, those directions will be switched.

There are many ways to code motors and motor groups. Below is a list of all Motor and Motor Group methods:

**Actions — Stop and spin motors and motor groups.**
- [<code>spin</code>](#spin) — Spins a motor or motor group forward or reverse forever.
- [<code>spin_for</code>](#spin-for) — Spins a motor or motor group for a specific distance.
- [<code>spin_to_position</code>](#spin-to-position) — Spins a motor or motor group to a specific position.
- [<code>stop</code>](#stop) — Stops a motor or motor group from spinning.

**Mutators — Adjust motor and motor group settings.**
- [<code>set_position</code>](#set-position) — Changes the motor or motor group's current position to a new value.
- [<code>set_velocity</code>](#set-velocity) — Tells a motor or motor group how fast to spin.
- [<code>set_stopping</code>](#set-stopping) — Sets how a motor or motor group will stop moving: by braking, coasting, or holding.
- [<code>set_max_torque</code>](#set-max-torque) — Sets how hard a motor or motor group is allowed to push while spinning.
- [<code>set_timeout</code>](#set-timeout) — Sets how much time a motor or motor group will try to finish a movement.
- [<code>set_reversed</code>](#set-reversed) — Changes whether a motor's spin direction is reversed.
- [<code>reset_position</code>](#reset-position) — Changes a motor or motor group's current position to 0.

**Getters — Check motor and motor group status.**
- [<code>is_done</code>](#is-done) — Returns whether the motor or motor group is finished moving, as a Boolean value.
- [<code>is_spinning</code>](#is-spinning) — Returns whether the motor or motor group is spinning, as a Boolean value.
- [<code>position</code>](#position) — Returns the motor or motor group's current position.
- [<code>velocity</code>](#velocity) — Returns how fast the motor or motor group is spinning.
- [<code>current</code>](#current) — Returns how much electrical current the motor or motor group is using.
- [<code>power</code>](#power) — Returns how much power the motor or motor group is using.
- [<code>torque</code>](#torque) — Returns how much torque the motor or motor group is using.
- [<code>efficiency</code>](#efficiency) — Returns how efficiently the motor or motor group is using power.
- [<code>temperature</code>](#temperature) — Returns the temperature of the motor or motor group.
- [<code>count</code>](#count) — Returns the number of motors in a motor group.
- [<code>get_timeout</code>](#get-timeout) — Returns the motor or motor group's current timeout duration.

**Constructors — Manually initialize and configure motors and motor groups.**
- [<code>Motor</code>](#motor) — Creates a motor.
- [<code>MotorGroup</code>](#motorgroup) — Creates a motor group.

## Actions

### spin

```{vexcode}
id: v5_motion_motor_spin
```

```{vexcode}
id: v5_motion_motor_spin_at_voltage
```

```{vexcode_new}
id: v5_motion_motor_spin
```

```{vexcode_new}
id: v5_motion_motor_spin_at_voltage
```

<code>spin</code> spins a motor or motor group forward or reverse forever. The motor or motor group will continue to spin until it is given another action, like spinning in a different direction or stopping.

**Usage:**<br>
<code>motor_1.spin(direction, velocity, units)</code>

|       Parameters       | Description |
|:---------------------: | :--------------------------------------------------------------------|
| <code>direction</code> | The direction the motor or motor group spins: <code>FORWARD</code> or <code>REVERSE</code>. |
| <code>velocity</code> | Optional. The velocity to spin with from 0% to 100% when using <code>PERCENT</code>. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code>  | Optional. The velocity unit:<ul><li><code>PERCENT</code></li><li><code>RPM</code> (default) — Rotations per minute</li><li><code>VelocityUnits.DPS</code> — Degrees per second</li><li><code>VOLT</code> — Voltage</li></ul>  |

```python
# Spin the motor, then stop
motor_1.spin(FORWARD)
wait(1, SECONDS)
motor_1.stop()
```

### spin_for

```{vexcode}
id: v5_motion_motor_spin_for
```

```{vexcode_new}
id: v5_motion_motor_spin_for
```

<code>spin_for</code> spins a motor or motor group for a specific distance. The spin is relative to the current position of the motor or motor group. The project will wait until the motor or motor group is done spinning before the next line of code runs.

**Usage:**<br>
<code>motor_1.spin_for(direction, angle, units, velocity, units_v, wait)</code>

| Parameters | Description |
|:----------: | :-------------|
| <code>direction</code> | The direction the motor or motor group spins: <code>FORWARD</code> or <code>REVERSE</code>. |
| <code>angle</code>      | The distance the motor or motor group spins. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code>      | Optional. The distance unit: <code>DEGREES</code> (default) or <code>TURNS</code>. |
| <code>velocity</code>   | Optional. The velocity to spin with from 0% to 100% when using <code>PERCENT</code>. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units_v</code>    | Optional. The velocity unit:<ul><li><code>PERCENT</code></li><li><code>RPM</code> (default) — Rotations per minute</li></ul> |
| <code>wait</code>       | Optional. <ul><li><code>wait=True</code> (default) — Makes the project wait until the motor or motor group is done spinning before the next line of code runs.</li><li><code>wait=False</code> — Makes the next line of code run right away.</li></ul> |

```python
# Spin the motor forward once, then reset
motor_1.spin_for(FORWARD, 90, DEGREES)
wait(1, SECONDS)
motor_1.spin_for(REVERSE, 90, DEGREES)
```

### spin_to_position

```{vexcode}
id: v5_motion_motor_spin_to_position
```

```{vexcode_new}
id: v5_motion_motor_spin_to_position
```

<code>spin_to_position</code> spins a motor or motor group to a specific position.

A motor or motor group's position is how far it has spun, measured in <code>DEGREES</code> or <code>TURNS</code>. One turn is equal to 360 degrees. At the beginning of a project, the motor or motor group position is set to 0 degrees. The motor or motor group position can also be set using the [<code>set_position</code>](#set-position) method.

Position values are absolute. This means the direction of the spin depends on the motor or motor group's current position.

For example, if the motor or motor group starts at 0 degrees and spins to a position of 720 degrees, it will spin forward two turns. If it then spins to a position of 360 degrees, it will spin reverse one turn, because 360 is less than 720.

**Usage:**<br>
<code>motor_1.spin_to_position(rotation, units, velocity, units_v, wait)</code>

| Parameters | Description |
|:----------: | :-------------|
| <code>rotation</code>   | The position value the motor or motor group will spin to. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code>      | The position unit: <code>DEGREES</code> or <code>TURNS</code>. |
| <code>velocity</code>   | Optional. The velocity to spin with from 0% to 100% when using <code>PERCENT</code>. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units_v</code>    | Optional. The velocity unit:<ul><li><code>PERCENT</code></li><li><code>RPM</code> — Rotations per minute</li><li><code>VelocityUnits.DPS</code> — Degrees per second</li></ul> |
| <code>wait</code>       | Optional. <ul><li><code>wait=True</code> (default) — Makes the project wait until the motor or motor group is done spinning before the next line of code runs.</li><li><code>wait=False</code> — Makes the next line of code run right away.</li></ul> |

```python
# Spin the motor to the new 0 position
motor_1.set_position(180, DEGREES)
motor_1.spin_to_position(0, DEGREES)
```

### stop

```{vexcode}
id: v5_motion_motor_stop
```

```{vexcode_new}
id: v5_motion_motor_stop
```

<code>stop</code> stops a motor or motor group from spinning.

**Usage:**<br>
<code>motor_1.stop(mode)</code>

| Parameters | Description                   |
| :--------: | :---------------------------- |
| <code>mode</code> | Optional. How the motor or motor group will stop: <ul><li><code>BRAKE</code> — Stops immediately.</li><li><code>COAST</code> — Slows to a stop.</li><li><code>HOLD</code> — Stops immediately and holds the motor's position.</li></ul> |

```python
# Spin the motor, then stop
motor_1.spin(FORWARD)
wait(1, SECONDS)
motor_1.stop()
```

## Mutators

### set_position

```{vexcode}
id: v5_motion_motor_set_position
```

```{vexcode_new}
id: v5_motion_motor_set_position
```

A motor or motor group's position is how far it has spun, measured in <code>DEGREES</code> or <code>TURNS</code>. One turn is equal to 360 degrees. <code>set_position</code> changes the motor or motor group's current position to a new value.

For example, if a motor or motor group has spun to 180 degrees, setting the position to 0 degrees will reset that position from 180 to 0 degrees. Then the motor or motor group can spin to positions based on that new value.

**Usage:**<br>
<code>motor_1.set_position(position, units)</code>

| Parameters | Description |
|:----------: | :-------------|
| <code>position</code>      | The position value to set for the motor or motor group. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code>      | Optional. The position unit: <code>DEGREES</code> (default) or <code>TURNS</code>.  |

```python
# Spin the motor to the new 0 position
motor_1.set_position(180, DEGREES)
motor_1.spin_to_position(0, DEGREES)
```

### set_velocity

```{vexcode}
id: v5_motion_motor_set_velocity
```

```{vexcode_new}
id: v5_motion_motor_set_velocity
```

<code>set_velocity</code> tells a motor or motor group how fast to spin. A higher percentage makes the motor or motor group spin faster and a lower percentage makes the motor or motor group spin slower.

Every project begins with each motor or motor group spinning at 50% velocity by default.

**Note:** A higher velocity makes the motor or motor group spin faster, but it may be less precise. A lower velocity makes the motor or motor group spin slower, but it can be more precise.

**Usage:**<br>
<code>motor_1.set_velocity(velocity, units)</code>

| Parameters | Description |
|:----------: | :-------------|
| <code>velocity</code>   | The velocity to spin with from 0% to 100% when using <code>PERCENT</code>. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code>      | Optional. The velocity unit:<ul><li><code>PERCENT</code></li><li><code>RPM</code> (default) — Rotations per minute</li><li><code>VelocityUnits.DPS</code> — Degrees per second</li></ul> |

```python
# Spin forward at the default velocity
motor_1.spin_for(FORWARD, 100)
wait(1, SECONDS)

# Spin slower
motor_1.set_velocity(20, PERCENT)
motor_1.spin_for(FORWARD, 100)
wait(1, SECONDS)

# Spin faster
motor_1.set_velocity(100, PERCENT)
motor_1.spin_for(FORWARD, 100)
wait(1, SECONDS)
```

### set_stopping

```{vexcode}
id: v5_motion_motor_set_stopping
```

```{vexcode_new}
id: v5_motion_motor_set_stopping
```

<code>set_stopping</code> sets how a motor or motor group will stop moving: by braking, coasting, or holding.

**Usage:**<br>
<code>motor_1.set_stopping(mode)</code>

| Parameters | Description |
|:----------: | :-------------|
| <code>mode</code>       | How the motor or motor group will stop: <ul><li><code>BRAKE</code> — Stops immediately.</li><li><code>COAST</code> — Slows to a stop.</li><li><code>HOLD</code> — Stops immediately and holds the motor's position.</li></ul> |

If this method is not used, the motor will use <code>BRAKE</code> when stopping.

### set_max_torque

```{vexcode}
id: v5_motion_motor_set_max_torque
```

```{vexcode_new}
id: v5_motion_motor_set_max_torque
```

Torque shows how hard a motor or motor group can push or pull while it spins.

<code>set_max_torque</code> sets the most torque a motor or motor group is allowed to use.

A higher percentage lets the motor or motor group push harder, like when lifting a heavy object. A lower percentage limits how hard the motor or motor group can push. This can help protect the robot if the motor or motor group gets stuck or reaches the end of how far it can move.

Every project begins with each motor or motor group's torque at 50% by default.

**Usage:**<br>
<code>motor_1.set_max_torque(value, units)</code>

| Parameters | Description |
|:----------: | :-------------|
| <code>value</code>      | The max torque the motor or motor group can use. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code>      | Optional. The torque unit:<ul><li><code>PERCENT</code></li><li><code>TorqueUnits.NM</code> (default) — Newton meters</li><li><code>TorqueUnits.INLB</code> — Inch pounds</li><li><code>CurrentUnits.AMP</code></li></ul> |

### set_timeout

```{vexcode}
id: v5_motion_motor_set_timeout
```

```{vexcode_new}
id: v5_motion_motor_set_timeout
```

<code>set_timeout</code> sets how much time a motor or motor group will try to finish a movement. If the motor or motor group cannot finish in that time, it will stop trying and move on to the next line of code. This keeps the motor or motor group from getting stuck on a movement.

**Usage:**<br>
<code>motor_1.set_timeout(value, units)</code>

| Parameters | Description |
|:----------: | :-------------|
| <code>value</code>      | The amount of time the motor or motor group can try to finish a movement. This can be a positive <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code>      | Optional. The unit of time:<ul><li><code>SECONDS</code></li><li><code>MSEC</code> (default) — Milliseconds</li></ul> |

### set_reversed

<code>set_reversed</code> changes whether a motor's spin direction is reversed. This method works the same as setting the <code>reverse</code> parameter to <code>True</code> when constructing a [<code>Motor</code>](#motor).

**Note:** This method will **only** work with a motor and not a motor group.

**Usage:**<br>
<code>motor_1.set_reversed(value)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>value</code> | Whether the motor's direction is reversed:<ul><li><code>True</code> — Reverses the motor's direction.</li><li><code>False</code> — Returns the motor's direction to its default.</li></ul> |

### reset_position

<code>reset_position</code> changes the motor or motor group's current position to 0.

**Usage:**<br>
<code>motor_1.reset_position()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## Getters

### is_done

```{vexcode}
id: v5_motion_motor_is_done
```

```{vexcode_new}
id: v5_motion_motor_is_done
```

<code>is_done</code> returns whether the motor or motor group is finished moving, as a Boolean value. This can be used to control the timing of other behaviors based on the motor's movement.

- <code>True</code> — The motor or motor group is finished moving.
- <code>False</code> — The motor or motor group is still moving.

This method works together with the following Motion methods that have the <code>wait</code> parameter: [<code>spin_for</code>](#spin-for) and [<code>spin_to_position</code>](#spin-to-position).

**Usage:**<br>
<code>motor_1.is_done()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

```python
# Drive forward until the motor is done spinning
motor_1.spin_for(FORWARD, 200, wait=False)
while True:
  if motor_1.is_done():
    drivetrain.stop()
  else:
    drivetrain.drive(FORWARD)
```

### is_spinning

```{vexcode}
id: v5_motion_motor_is_spinning
```

```{vexcode_new}
id: v5_motion_motor_is_spinning
```

<code>is_spinning</code> returns whether the motor or motor group is spinning, as a Boolean value. This can be used to control the timing of other behaviors based on the motor's movement.

- <code>True</code> — The motor or motor group is spinning.
- <code>False</code> — The motor or motor group is not spinning.

This method works together with the following Motion methods that have the <code>wait</code> parameter: [<code>spin_for</code>](#spin-for) and [<code>spin_to_position</code>](#spin-to-position).

**Usage:**<br>
<code>motor_1.is_spinning()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

```python
# Drive forward until the motor is done spinning
motor_1.spin_for(FORWARD, 200, wait=False)
while True:
  if motor_1.is_spinning():
    drivetrain.drive(FORWARD)
  else:
    drivetrain.stop()
```

### position

```{vexcode}
id: v5_motion_motor_position
```

```{vexcode_new}
id: v5_motion_motor_position
```

A motor or motor group's position is how far it has spun, measured in <code>DEGREES</code> or <code>TURNS</code>. One turn is equal to 360 degrees. <code>position</code> returns the motor or motor group's current position.

At the beginning of a project, the motor or motor group position is set to 0 degrees. If the motor or motor group spins one turn forward, the position will be 360 degrees or 1 turn. If the motor or motor group spins the other direction, the position will be negative.

**Usage:**<br>
<code>motor_1.position(units)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>units</code> | Optional. The unit to return the motor or motor group position in: <code>DEGREES</code> (default) or <code>TURNS</code>. |

```python
# Display the motor's position after spinning
brain.screen.print(motor_1.position())
brain.screen.next_row()

motor_1.spin(FORWARD)
wait(1, SECONDS)
brain.screen.print(motor_1.position())

motor_1.stop()
```

### velocity

```{vexcode}
id: v5_motion_motor_velocity
```

```{vexcode_new}
id: v5_motion_motor_velocity
```

<code>velocity</code> returns how fast the motor or motor group is spinning, as a percentage from -100% to 100% or as rotations per minute from -127 rpm to 127 rpm.

A positive value means the motor or motor group is spinning forward. A negative value means it is spinning in reverse.

**Usage:**<br>
<code>motor_1.velocity(units)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>units</code> | Optional. The velocity unit to return:<ul><li><code>PERCENT</code></li><li><code>RPM</code> (default) — Rotations per minute</li><li><code>VelocityUnits.DPS</code> — Degrees per second</li></ul> |

### current

```{vexcode}
id: v5_motion_motor_current
```

```{vexcode_new}
id: v5_motion_motor_current
```

<code>current</code> returns how much electrical current the motor or motor group is using, measured in amps from 0.0 to 1.2 A. Current is the amount of electricity flowing through the motor or motor group.

A higher current value means the motor or motor group is using more electrical current. This can happen when the motor or motor group is lifting something heavy, pushing against an object, or trying to move when it is stuck.

This can be used to check if the motor or motor group is struggling during a movement. If current stays high, the motor may get warmer or use power less efficiently.

**Usage:**<br>
<code>motor_1.current(units)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>units</code> | Optional. The current unit to return:<ul><li><code>CurrentUnits.AMP</code> (default) — Amps</li></ul> |

### power

```{vexcode}
id: v5_motion_motor_power
```

```{vexcode_new}
id: v5_motion_motor_power
```

<code>power</code> returns how much power the motor or motor group is using, measured in watts from 0.0 to 22.0 W. Power shows how quickly the motor or motor group is using energy.

A higher power value means the motor or motor group is using energy faster. This can happen when the motor or motor group is lifting something heavy, pushing against an object, or trying to move when it is stuck.

This can be used to compare movements or check if the motor or motor group is struggling. If power stays high, the motor may get warmer or use energy less efficiently.

**Usage:**<br>
<code>motor_1.power(units)</code>

| Parameters | Description |
|:-|--|
| <code>units</code> | Optional. The power unit to return:<ul><li><code>PowerUnits.WATT</code> (default) — Watt</li></ul> |

### torque

```{vexcode}
id: v5_motion_motor_torque
```

```{vexcode_new}
id: v5_motion_motor_torque
```

Torque shows how hard a motor or motor group is twisting, pushing, or pulling while it spins.

<code>torque</code> returns how much torque the motor or motor group is using, measured in inch-pounds (InLb) from 0.0 to 22.0 or Newton-meters (Nm) from 0.0 to 2.1.

A higher torque value means the motor or motor group is pushing or pulling harder. This can happen when the motor or motor group is lifting something heavy, pushing against an object, or trying to move when it is stuck.

This can be used to check if the motor or motor group is struggling or to compare how much push different movements need.

To set the torque of a motor or motor group, use [<code>set_max_torque</code>](#set-max-torque).

**Usage:**<br>
<code>motor_1.torque(units)</code>

| Parameters | Description |
|:-|--|
| <code>units</code> | The torque unit to return:<ul><li><code>TorqueUnits.NM</code> (default) — Newton meters</li><li><code>TorqueUnits.INLB</code> — Inch pounds</li></ul> |

### efficiency

```{vexcode}
id: v5_motion_motor_efficiency
```

```{vexcode_new}
id: v5_motion_motor_efficiency
```

<code>efficiency</code> returns how efficiently the motor or motor group is using power, as a percentage from 0% to 100%.

Efficiency shows how much of the motor or motor group's power is being used for movement. A higher efficiency value means more of the motor or motor group's power is being used to move. A lower efficiency value can happen when the motor or motor group is working hard but not moving much, like when it is stuck or pushing against an object.

This can be used to compare movements or check if the motor or motor group is wasting power instead of using it for movement.

**Usage:**<br>
<code>motor_1.efficiency(units)</code>

| Parameters | Description |
|:-|--|
| <code>units</code> | Optional. The efficiency unit to return:<ul><li><code>PERCENT</code> (default)</li></ul> |


### temperature

```{vexcode}
id: v5_motion_motor_temperature
```

```{vexcode_new}
id: v5_motion_motor_temperature
```

<code>temperature</code> returns the temperature of the motor or motor group.

Motor temperature shows how warm the motor or motor group is. A higher temperature means the motor or motor group is getting warmer while it works. The motor should stay below 55°C to keep working at full performance.

If the motor or motor group gets too hot, it will lower its maximum current to protect itself. At 70°C, a motor will stop running until it cools down.

This can be used to check if the motor or motor group is getting too hot during repeated movements, long runs, or when it is pushing against an object.

**Usage:**<br>
<code>motor_1.temperature(units)</code>

| Parameters | Description |
|:-|--|
| <code>units</code> | Optional. The temperature unit to return:<ul><li><code>TemperatureUnits.CELSIUS</code> (default)</li><li><code>TemperatureUnits.FAHRENHEIT</code></li><li><code>PERCENT</code></li></ul> |

### count

<code>count</code> returns the number of motors in a motor group.

**Note:** This method will **only** work with a motor group.

**Usage:**<br>
<code>motor_group_1.count()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

### get_timeout

<code>get_timeout</code> returns the motor or motor group's current [timeout](#set-timeout) in milliseconds.

**Usage:**<br>
<code>motor_1.get_timeout()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## Constructors

Constructors are used to manually create <code>Motor</code> and <code>MotorGroup</code> objects outside of the Devices window.

### Motor

<code>Motor</code> creates a motor.

**Usage:**<br>
<code>Motor(port, gears, reverse)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The Smart Port that the motor is connected to, written as <code>Ports.PORTx</code>, where x is the port number. |
| <code>gears</code>   | Optional. The motor's gear ratio:<ul><li><code>GearSetting.RATIO_1_1</code> (default) — 1:1 ratio</li><li><code>GearSetting.RATIO_2_1</code> — 2:1 ratio</li><li><code>GearSetting.RATIO_3_1</code> — 3:1 ratio</li></ul> |
| <code>reverse</code> | Optional. Sets whether the motor's spin direction is reversed:<ul><li><code>True</code> — Makes <code>FORWARD</code> spin clockwise.</li><li><code>False</code> (default) — Makes <code>FORWARD</code> spin counterclockwise.</li></ul> |

```python
# Create a Motor in Port 1 with default values
motor_1 = Motor(Ports.PORT1)
```

```python
"""
Create a motor with the following values:
- In Port 1
- 2:1 ratio
- Reversed
"""
motor_1 = Motor(Ports.PORT1, GearSetting.RATIO_2_1, True)
```

### MotorGroup

<code>MotorGroup</code> creates a motor group.

**Usage:**<br>
<code>MotorGroup(motors)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>motors</code>    | The names of previously created <code>Motor</code> objects to put in the motor group, separated by commas (<code>,</code>). Up to 12 <code>Motor</code> objects can be added to the group. |

```python
# Create the Motors
motor_1 = Motor(Ports.PORT1)
motor_2 = Motor(Ports.PORT2)

# Create a Motor Group
motor_group_1 = MotorGroup(motor_1, motor_2)
```