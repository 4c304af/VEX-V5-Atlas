---
title: 6-Axis Arm | VEX V5 - Python API
description: Explore the Python API reference for the VEX 6-Axis Robotic Arm with VEX V5. Find detailed descriptions for methods, usage, and examples.
---

```{highlight} python
:linenothreshold: 5
```

# 6-Axis Arm

```{contents}
:local: true
```


## Introduction

The VEX **6-Axis Robotic Arm** can move an end effector in three-dimensional space, control its orientation using yaw, roll, and pitch rotations, and use attached tools such as the Magnet Pickup Tool or Pen Holder Tool.

The 6-Axis Arm is not configured as a device in VEXcode V5. To use it in a VEX V5 Python project, manually create an <code>Arm</code> object in code with the Smart Port that the 6-Axis Arm is connected to.

The examples on this page use a manually constructed 6-Axis Arm named <code>arm1</code>.

Below is a list of all available methods:

**Actions — Move the 6-Axis Arm to positions or orientations.**
- [<code>move_to</code>](#move-to) — Moves the end effector to a specified x, y, and z coordinate.
- [<code>move_inc</code>](#move-inc) — Moves the end effector by a specified distance from its current position.
- [<code>move_end_effector_to</code>](#move-end-effector-to) — Rotates the end effector to a specified yaw, roll, and pitch orientation.
- [<code>move_end_effector_inc</code>](#move-end-effector-inc) — Rotates the end effector by a specified yaw, roll, and pitch amount.

**Mutators — Configure movement, tools, and control settings.**
- [<code>set_speed</code>](#set-speed) — Sets the movement speed used by the 6-Axis Arm.
- [<code>set_end_effector_type</code>](#set-end-effector-type) — Sets the type of end effector attached to the 6-Axis Arm.
- [<code>set_end_effector_magnet</code>](#set-end-effector-magnet) — Engages or releases the Magnet Pickup Tool.
- [<code>set_pen_offset</code>](#set-pen-offset) — Sets the z-axis offset used with the Pen Holder Tool.
- [<code>set_control_stop</code>](#set-control-stop) — Enables control stop for the 6-Axis Arm.
- [<code>set_timeout</code>](#set-timeout) — Sets the timeout used by 6-Axis Arm movement methods.

**Getters — Return motion status, position, orientation, and connection values.**
- [<code>is_done</code>](#is-done) — Returns whether the 6-Axis Arm has finished moving.
- [<code>is_crashed</code>](#is-crashed) — Returns whether the 6-Axis Arm has crashed while moving.
- [<code>get_x</code>](#get-x) — Returns the current x position of the end effector.
- [<code>get_y</code>](#get-y) — Returns the current y position of the end effector.
- [<code>get_z</code>](#get-z) — Returns the current z position of the end effector.
- [<code>get_pitch</code>](#get-pitch) — Returns the current pitch of the end effector.
- [<code>get_roll</code>](#get-roll) — Returns the current roll of the end effector.
- [<code>get_yaw</code>](#get-yaw) — Returns the current yaw of the end effector.
- [<code>can_arm_reach_to</code>](#can-arm-reach-to) — Returns whether the 6-Axis Arm can reach a specified position.
- [<code>can_arm_reach_inc</code>](#can-arm-reach-inc) — Returns whether the 6-Axis Arm can move by a specified distance.
- [<code>can_end_effector_reach_to</code>](#can-end-effector-reach-to) — Returns whether the end effector can reach a specified orientation.
- [<code>can_end_effector_reach_inc</code>](#can-end-effector-reach-inc) — Returns whether the end effector can rotate by a specified amount.
- [<code>get_timeout</code>](#get-timeout) — Returns the current timeout value used by movement methods.
- [<code>is_connected</code>](#is-connected) — Returns whether the 6-Axis Arm is connected to the V5 Brain.

**Callbacks — Run functions when arm events occur.**
- [<code>control_stopped</code>](#control-stopped) — Registers a function to run when control stop is enabled.
- [<code>crashed</code>](#crashed) — Registers a function to run when a crash is detected.

**Constructor — Manually create a 6-Axis Arm object.**
- [<code>Arm</code>](#arm) — Creates a 6-Axis Arm object.

## Actions

### move_to


<code>move_to</code> moves the 6-Axis Arm to a specified x, y, and z coordinate.

The x, y, and z coordinates describe the position of the end effector in three-dimensional space. Use [<code>can_arm_reach_to</code>](#can-arm-reach-to) before this method if the target position may be outside the 6-Axis Arm's reachable workspace.

**Usage:**<br>
<code>arm1.move_to(x, y, z, wait)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>x</code> | The x-coordinate of the target position in millimeters. |
| <code>y</code> | The y-coordinate of the target position in millimeters. |
| <code>z</code> | The z-coordinate of the target position in millimeters. |
| <code>wait</code> | Optional. <code>wait=True</code> (default) makes the project wait until the movement is complete before continuing. <code>wait=False</code> starts the movement and immediately continues to the next line of code. |

```python
# Move the 6-Axis Arm to (40, 140, 210)
arm1.move_to(40, 140, 210)
```

```python
# Start moving, then print the y-position while the arm moves
arm1.move_to(-100, 200, 100, wait=False)

while not arm1.is_done():
    brain.screen.print(arm1.get_y())
    brain.screen.next_row()
    wait(0.25, SECONDS)
```

### move_inc


<code>move_inc</code> moves the 6-Axis Arm by a specified distance from its current position along the x, y, and z axes.

Use this method to move relative to where the end effector is now. Use [<code>can_arm_reach_inc</code>](#can-arm-reach-inc) before this method if the movement may place the 6-Axis Arm outside its reachable workspace.

**Usage:**<br>
<code>arm1.move_inc(x, y, z, wait)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>x</code> | The distance to move along the x-axis in millimeters. |
| <code>y</code> | The distance to move along the y-axis in millimeters. |
| <code>z</code> | The distance to move along the z-axis in millimeters. |
| <code>wait</code> | Optional. <code>wait=True</code> (default) makes the project wait until the movement is complete before continuing. <code>wait=False</code> starts the movement and immediately continues to the next line of code. |

```python
# Move the 6-Axis Arm 100 millimeters along the y-axis
arm1.move_inc(0, 100, 0)
```

### move_end_effector_to


<code>move_end_effector_to</code> rotates the 6-Axis Arm's end effector to a specified yaw, roll, and pitch orientation.

Orientation describes how the end effector is rotated. <code>yaw</code> rotates around the z-axis, <code>roll</code> rotates around the x-axis, and <code>pitch</code> rotates around the y-axis.

**Usage:**<br>
<code>arm1.move_end_effector_to(yaw, roll, pitch, wait)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>yaw</code> | The target yaw angle, in degrees. |
| <code>roll</code> | The target roll angle, in degrees. |
| <code>pitch</code> | The target pitch angle, in degrees. |
| <code>wait</code> | Optional. <code>wait=True</code> (default) makes the project wait until the movement is complete before continuing. <code>wait=False</code> starts the movement and immediately continues to the next line of code. |

```python
# Rotate the end effector to 90 degrees of roll
arm1.move_end_effector_to(0, 90, 0)
```

### move_end_effector_inc


<code>move_end_effector_inc</code> rotates the 6-Axis Arm's end effector by a specified yaw, roll, and pitch amount from its current orientation.

Use this method to rotate relative to the end effector's current yaw, roll, or pitch.

**Usage:**<br>
<code>arm1.move_end_effector_inc(yaw, roll, pitch, wait)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>yaw</code> | The change in yaw, in degrees. |
| <code>roll</code> | The change in roll, in degrees. |
| <code>pitch</code> | The change in pitch, in degrees. |
| <code>wait</code> | Optional. <code>wait=True</code> (default) makes the project wait until the movement is complete before continuing. <code>wait=False</code> starts the movement and immediately continues to the next line of code. |

```python
# Rotate the end effector -50 degrees in pitch
arm1.move_end_effector_inc(0, 0, -50)
```

## Mutators

### set_speed


<code>set_speed</code> sets the movement speed used by the 6-Axis Arm for movement methods.

The 6-Axis Arm speed is set to 50% at the start of a project.

**Usage:**<br>
<code>arm1.set_speed(speed)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>speed</code> | The movement speed of the 6-Axis Arm, from <code>1</code> to <code>100</code> percent. |

```python
# Set the 6-Axis Arm speed to 30%
arm1.set_speed(30)
```

### set_end_effector_type


<code>set_end_effector_type</code> sets the type of end effector attached to the 6-Axis Arm.

When the end effector type is changed, the 6-Axis Arm automatically adjusts its z-offset to match the selected tool. The end effector type is set to <code>MAGNET</code> at the start of a project.

**Usage:**<br>
<code>arm1.set_end_effector_type(type)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>type</code> | The tool attached to the 6-Axis Arm: <code>MAGNET</code> (Magnet Pickup Tool) or <code>PEN</code> (Pen Holder Tool). |

```python
# Set the end effector type to the Pen Holder Tool
arm1.set_end_effector_type(PEN)
```

### set_end_effector_magnet


<code>set_end_effector_magnet</code> engages or releases the Magnet Pickup Tool.

The magnet state stays active until another <code>set_end_effector_magnet</code> method changes it. The magnet state is reset to <code>False</code> at the start of a project.

**Usage:**<br>
<code>arm1.set_end_effector_magnet(state)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>state</code> | The Magnet Pickup Tool state: <code>True</code> to pick up and hold objects or <code>False</code> to drop any held object and stop picking up new objects. |

```python
# Pick up objects and then drop them
arm1.set_end_effector_type(MAGNET)
arm1.set_end_effector_magnet(True)
wait(2, SECONDS)
arm1.set_end_effector_magnet(False)
```

### set_pen_offset


<code>set_pen_offset</code> sets the z-axis offset used when the Pen Holder Tool is attached to the 6-Axis Arm.

Set the end effector type to <code>PEN</code> before using this method. If the Pen Holder Tool is not selected, this method has no effect.

The pen offset is the distance from the top of the Pen Holder Tool to the tip of the Dry-Erase Marker. At the start of a project, the pen offset is set to <code>0</code>. A pen offset of <code>0</code> places the arm's z-axis origin at the point where the Pen Holder Tool connects to the 6-Axis Arm.

**Usage:**<br>
<code>arm1.set_pen_offset(zOffset)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>zOffset</code> | The pen offset value in millimeters. |

```python
# Set the end effector type to the Pen Holder Tool and set the pen offset
arm1.set_end_effector_type(PEN)
arm1.set_pen_offset(25)
```

### set_control_stop


<code>set_control_stop</code> enables control stop for the 6-Axis Arm.

When control stop is enabled, the 6-Axis Arm immediately stops any movement and will not run any further Arm movement methods until the project is restarted.

**Usage:**<br>
<code>arm1.set_control_stop(state)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>state</code> | Optional. <code>True</code> (default) enables control stop. <code>False</code> does not enable control stop. |

```python
# Stop the 6-Axis Arm and prevent further movement
arm1.set_control_stop()
```

### set_timeout

<code>set_timeout</code> sets the timeout value used when moving the 6-Axis Arm.

If a movement does not finish before the timeout is reached, the project continues to the next line of code.

**Usage:**<br>
<code>arm1.set_timeout(timeout, units)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>timeout</code> | The new timeout value. |
| <code>units</code> | Optional. The time unit: <code>MSEC</code> (milliseconds, default), <code>SECONDS</code>, or <code>SEC</code>. |

```python
# Set the 6-Axis Arm timeout to 2 seconds
arm1.set_timeout(2, SECONDS)
```

## Getters

### is_done


<code>is_done</code> returns whether the 6-Axis Arm has finished moving.

This method is useful after a movement method is called with <code>wait=False</code>.

- <code>True</code> — The 6-Axis Arm has finished moving.
- <code>False</code> — The 6-Axis Arm is still moving.

**Usage:**<br>
<code>arm1.is_done()</code>

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Display the 6-Axis Arm's y-position while it moves
arm1.move_to(-100, 200, 100, wait=False)

while not arm1.is_done():
    brain.screen.print(arm1.get_y())
    brain.screen.next_row()
    wait(0.25, SECONDS)
```

### is_crashed


<code>is_crashed</code> returns whether the 6-Axis Arm has crashed while moving.

When a crash is detected, the 6-Axis Arm stops motor movement and may appear to go limp. This reduces strain and helps protect the motors from accidental damage.

- <code>True</code> — The 6-Axis Arm has crashed.
- <code>False</code> — The 6-Axis Arm has not crashed.

**Usage:**<br>
<code>arm1.is_crashed()</code>

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Quickly move to a new location
arm1.set_speed(100)
arm1.move_to(-30, 240, 40, wait=False)

# While moving, check for a crash
while True:
    if arm1.is_crashed():
        # Indicate a crash with the Brain screen
        brain.screen.print("Crash Detected")
        break

    wait(5, MSEC)
```

### get_x


<code>get_x</code> returns the current x position of the end effector in millimeters.

Use this method to read where the end effector is currently located along the x-axis.

**Usage:**<br>
<code>arm1.get_x()</code>

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Print the current x position of the 6-Axis Arm
brain.screen.print(arm1.get_x())
```

### get_y


<code>get_y</code> returns the current y position of the end effector in millimeters.

Use this method to read where the end effector is currently located along the y-axis.

**Usage:**<br>
<code>arm1.get_y()</code>

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Print the current y position of the 6-Axis Arm
brain.screen.print(arm1.get_y())
```

### get_z


<code>get_z</code> returns the current z position of the end effector in millimeters.

Use this method to read where the end effector is currently located along the z-axis.

**Usage:**<br>
<code>arm1.get_z()</code>

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Print the current z position of the 6-Axis Arm
brain.screen.print(arm1.get_z())
```

### get_pitch


<code>get_pitch</code> returns the current pitch of the end effector in degrees.

**Usage:**<br>
<code>arm1.get_pitch()</code>

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Print the current pitch of the end effector
brain.screen.print(arm1.get_pitch())
```

### get_roll


<code>get_roll</code> returns the current roll of the end effector in degrees.

**Usage:**<br>
<code>arm1.get_roll()</code>

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Print the current roll of the end effector
brain.screen.print(arm1.get_roll())
```

### get_yaw


<code>get_yaw</code> returns the current yaw of the end effector in degrees.

**Usage:**<br>
<code>arm1.get_yaw()</code>

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Print the current yaw of the end effector
brain.screen.print(arm1.get_yaw())
```

### can_arm_reach_to


<code>can_arm_reach_to</code> returns whether the 6-Axis Arm can move the end effector to a specified x, y, and z coordinate.

Use this method to check a target position before using [<code>move_to</code>](#move-to).

- <code>True</code> — The 6-Axis Arm can reach the requested position.
- <code>False</code> — The 6-Axis Arm cannot reach the requested position.

**Usage:**<br>
<code>arm1.can_arm_reach_to(x, y, z)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>x</code> | The x-coordinate of the target position in millimeters. |
| <code>y</code> | The y-coordinate of the target position in millimeters. |
| <code>z</code> | The z-coordinate of the target position in millimeters. |

```python
# Move the 6-Axis Arm to (100, -20, 50) if it can reach
if arm1.can_arm_reach_to(100, -20, 50):
    arm1.move_to(100, -20, 50)
```

### can_arm_reach_inc


<code>can_arm_reach_inc</code> returns whether the 6-Axis Arm can move the end effector by a specified x, y, and z distance from its current position.

Use this method to check a relative movement before using [<code>move_inc</code>](#move-inc).

- <code>True</code> — The 6-Axis Arm can make the requested movement.
- <code>False</code> — The 6-Axis Arm cannot make the requested movement.

**Usage:**<br>
<code>arm1.can_arm_reach_inc(x, y, z)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>x</code> | The distance to move along the x-axis in millimeters. |
| <code>y</code> | The distance to move along the y-axis in millimeters. |
| <code>z</code> | The distance to move along the z-axis in millimeters. |

```python
# Increment the 6-Axis Arm 100 mm along the x-axis if possible
if arm1.can_arm_reach_inc(100, 0, 0):
    arm1.move_inc(100, 0, 0)
```

### can_end_effector_reach_to


<code>can_end_effector_reach_to</code> returns whether the end effector can rotate to a specified yaw, roll, and pitch orientation.

Use this method to check a target orientation before using [<code>move_end_effector_to</code>](#move-end-effector-to).

- <code>True</code> — The end effector can reach the requested orientation.
- <code>False</code> — The end effector cannot reach the requested orientation.

**Usage:**<br>
<code>arm1.can_end_effector_reach_to(yaw, roll, pitch)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>yaw</code> | The target yaw angle, in degrees. |
| <code>roll</code> | The target roll angle, in degrees. |
| <code>pitch</code> | The target pitch angle, in degrees. |

```python
# Rotate the end effector to 90 degrees of roll if possible
if arm1.can_end_effector_reach_to(0, 90, 0):
    arm1.move_end_effector_to(0, 90, 0)
```

### can_end_effector_reach_inc


<code>can_end_effector_reach_inc</code> returns whether the end effector can rotate by a specified yaw, roll, and pitch amount from its current orientation.

Use this method to check a relative orientation movement before using [<code>move_end_effector_inc</code>](#move-end-effector-inc).

- <code>True</code> — The end effector can make the requested rotation.
- <code>False</code> — The end effector cannot make the requested rotation.

**Usage:**<br>
<code>arm1.can_end_effector_reach_inc(yaw, roll, pitch)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>yaw</code> | The change in yaw, in degrees. |
| <code>roll</code> | The change in roll, in degrees. |
| <code>pitch</code> | The change in pitch, in degrees. |

```python
# Increment the end effector by 10 degrees of pitch if possible
if arm1.can_end_effector_reach_inc(0, 0, 10):
    arm1.move_end_effector_inc(0, 0, 10)
```

### get_timeout

<code>get_timeout</code> returns the timeout value used by 6-Axis Arm movement methods in milliseconds.

**Usage:**<br>
<code>arm1.get_timeout()</code>

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Print the current movement timeout in milliseconds
brain.screen.print(arm1.get_timeout())
```

### is_connected

<code>is_connected</code> returns whether the 6-Axis Arm is connected to the V5 Brain.

- <code>True</code> — The 6-Axis Arm is connected to the V5 Brain.
- <code>False</code> — The 6-Axis Arm is not connected to the V5 Brain.

**Usage:**<br>
<code>arm1.is_connected()</code>

| Parameters | Description |
| :--------: | :---------- |
|            | This method has no parameters. |

```python
# Print whether the 6-Axis Arm is connected
brain.screen.print(arm1.is_connected())
```

## Callbacks

### control_stopped


<code>control_stopped</code> registers a function that runs when control stop is enabled.

This method returns an instance of the <code>Event</code> class.

**Usage:**<br>
<code>arm1.control_stopped(callback, arg)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>callback</code> | A previously defined [function](Logic/Functions.md) that runs when control stop is enabled. |
| <code>arg</code> | Optional. A tuple containing arguments to pass to the callback function. See [Using Functions with Parameters](Logic/Functions.md#functions-with-parameters) for more information. |

```python
# Define a function to run when control stop is enabled
def when_control_stopped():
    brain.screen.print("The arm has been control stopped")

# Run when_control_stopped when the 6-Axis Arm is control stopped
arm1.control_stopped(when_control_stopped)
```

### crashed


<code>crashed</code> registers a function that runs when the 6-Axis Arm has crashed while moving.

When a crash is detected, the 6-Axis Arm stops motor movement and may appear to go limp. This reduces strain and helps protect the motors from accidental damage.

**Usage:**<br>
<code>arm1.crashed(callback)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>callback</code> | A previously defined [function](Logic/Functions.md) that runs when a crash is detected. |

```python
# Define what happens if a crash is detected
def arm_crash():
    brain.screen.print("Crash Detected")

# Run arm_crash when the 6-Axis Arm crashes
arm1.crashed(arm_crash)
```

## Constructors

### Arm

<code>Arm</code> creates a 6-Axis Arm object. The 6-Axis Arm must be manually constructed in VEXcode V5 before it can be used in a project.

**Usage:**<br>
<code>Arm(smartport)</code>

| Parameter | Description |
| :-------: | :---------- |
| <code>smartport</code> | The Smart Port that the 6-Axis Arm is connected to, written as <code>Ports.PORTx</code>, where <code>x</code> is the port number. |

```python
# Construct a 6-Axis Arm named arm1 with the Arm class
arm1 = Arm(Ports.PORT1)
```
