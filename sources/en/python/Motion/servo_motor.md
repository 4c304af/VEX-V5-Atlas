---
title: Servo Motor | VEX V5 - Python API
description: Explore the Python API reference for using a Servo Motor in VEXcode V5. Find detailed descriptions for its methods, parameters, and usage.
---

```{highlight} python
:linenothreshold: 5
```

# Servo Motor

```{contents}
:local: true
```

## Introduction

The **VEX 3-Wire Servo Motor** is a 3-wire device that can rotate to a specific position based on a control signal from the V5 Brain.

![The VEX 3-Wire Servo Motor.](/_static/img/motion/servo.png)

This page uses <code>servo_motor</code> as the example Servo Motor name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>set_position</code>](#set-position) – Moves a Servo Motor to a specified position between 0 and 100 degrees.

**Constructor – Manually initialize a Servo Motor.**
- [<code>Servo</code>](#servo) – Creates a Servo Motor.

## set_position

```{vexcode_new}
id: v5_motion_servo_set_position
```

<code>set_position</code> moves a Servo Motor to a specified position between 0 and 100 degrees.

**Note:** A Servo Motor begins each project by automatically centering itself at 50 degrees before completing any movements.

![A diagram of a servo motor showing the degrees that it can rotate, from 100 on the left, to 50 in the center, and 0 degrees on the right.](/_static/img/motion/servo-diagram.png)


**Usage:**<br>
<code>servo_motor.set_position(value, units)</code>

| Parameters | Description |
|:----------: | :-------------|
| <code>value</code>   | The position value to set for the Servo Motor. This can be an <code>integer</code> or decimal (<code>float</code>) from 0 to 100. |
| <code>units</code>      | The position unit: <code>DEGREES</code> or <code>PERCENT</code> (default). |

## Constructors

Constructors are used to manually create <code>Servo</code> objects, which are necessary for configuring a Servo Motor outside of VEXcode.

### Servo

<code>Servo</code> creates a Servo Motor.

**Usage:**<br>
<code>Servo(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Servo Motor is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>Ports.PORTx</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](../3-wire/expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create a Servo Motor in Port A
servo_motor = Servo(brain.three_wire_port.a)
```