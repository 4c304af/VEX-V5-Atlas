---
title: Python | VEX V5 - Python API
description: Explore the Python API reference for VEXcode V5. Find detailed descriptions, syntax, parameters, return values, and usage examples for every available command.
---

# Python

The VEX V5 Python API Reference explains what each command, method, and function does, what inputs it uses, what it returns, and how it can be used in a project.

Use this reference when you want to understand a command before adding it to a project, check what values it accepts or returns, or compare related commands in a category.

Python commands are used in VEXcode V5 Python projects. Blocks and C++ projects use the other API sections instead.

## How to Read a Method Entry

Most Python entries include the following parts:

- **Command name** - The official name of the command, method, or function.
- **Description** - Explains what the command does and when it is useful.
- **Usage** - Shows the syntax used to write the command in code.
- **Parameters** - Lists the inputs the command accepts and explains what each one does.
- **Return value** - Explains what the command reports back, if it returns a value.
- **Example code** - Shows one way the command can be used in a project.

## Common Python API Elements

| Element | What it means |
| :-----: | :------------ |
| **Method** | A command called on an object such as <code>drivetrain.drive(...)</code>. |
| **Function** | A command called directly, such as <code>wait(...)</code> or <code>print(...)</code>. |
| **Parameter** | A value passed into a method or function to control what it does. |
| **Optional parameter** | A parameter that can be left out so the default behavior is used. |
| **Return value** | A value a command reports back, such as a number, text, or Boolean. |

## Basic Python Vocabulary

| Term | What it means |
| :--: | :------------ |
| **Variable** | A name that stores a value, such as <code>speed = 50</code>. |
| **String** | Text inside quotes, such as <code>"Hello"</code>. |
| **Integer** | A positive or negative number, such as <code>90</code>. |
| **Float** | A number with a decimal, such as <code>25.5</code>. |
| **Boolean** | A value that is either <code>True</code> or <code>False</code>. |
| **Argument** | A value passed into a method or function call, such as <code>360.0</code> in <code>drivetrain.drive(FORWARD, 360.0, VelocityUnits.DPS)</code>. |

## Example Method Entry

### drive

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

```{toctree}
:caption: Python
:titlesonly: true
:hidden:

./Drivetrain
Motion/index
Vision/index
./Screen
Controller.md
Sensing/index
./Inertial
3-wire/index
Pneumatics/index
./Brain
./Sound
./SDcard
VEXlink/index
./Console
Logic/index
./Arm
./Magnet
./Competition
./Micropython_libraries
```
