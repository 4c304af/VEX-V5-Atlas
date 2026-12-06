---
title: Motor 393 | VEX V5 - Python API
description: Explore the Python API reference for using a Motor Controller 29 to control a Motor 393 in VEXcode V5. Find detailed descriptions for methods, parameters, and usage examples to code a Motor 393.
---

```{highlight} python
:linenothreshold: 5
```

# Motor 393

```{contents}
:local: true
```

## Introduction

A **Motor 393** is a DC motor controlled through a VEX Motor Controller 29 (MC29). The MC29 converts the Pulse Width Modulation (PWM) signal from a 3-wire Brain port into a variable voltage that drives the Motor 393.

![The VEX Motor Controller 29.](/_static/img/motion/mc-29.png)

This page uses <code>motor_393</code> as the example Motor 393 name. Replace it with your own configured name as needed.

Below is a list of available methods:

- [<code>spin</code>](#spin) – Spins a Motor 393 forward or reverse until stopped.
- [<code>stop</code>](#stop) – Stops a Motor 393 immediately.
- [<code>set_velocity</code>](#set-velocity) – Tells a Motor 393 how fast to spin.
- [<code>set_reversed</code>](#set-reversed) – Sets a Motor 393 to have its direction be reversed.

**Constructor – Manually initialize a Motor Controller 29.**
- [<code>Motor29</code>](#motor29) – Creates a Motor Controller 29.

## spin

```{vexcode}
id: v5_motion_motor393_spin
```

```{vexcode_new}
id: v5_motion_motor393_spin
```

<code>spin</code> rotates a connected Motor 393 in a specified direction using the [current motor velocity](#set-velocity).

**Usage:**<br>
<code>motor_393.spin(direction, velocity, units)</code>

|       Parameters       | Description |
|:---------------------: | :--------------------------------------------------------------------|
| <code>direction</code> | The direction in which to spin the Motor 393: <ul><li><code>FORWARD</code> – By default, this is counterclockwise</li><li><code>REVERSE</code> – By default, this is clockwise</li></ul> |
| <code>velocity</code> | Optional. The velocity to spin with from 0% to 100% when using <code>PERCENT</code>. This can be an <code>integer</code> or decimal (<code>float</code>). If the velocity is not specified or [previously set](#set-velocity), the default velocity is 50%. |
| <code>units</code>  | Optional. The velocity unit:<ul><li><code>PERCENT</code></li><li><code>RPM</code> (default) – Rotations per minute</li><li><code>VelocityUnits.DPS</code> – Degrees per second</li></ul>  |

## stop

```{vexcode}
id: v5_motion_motor393_stop
```

```{vexcode_new}
id: v5_motion_motor393_stop
```

<code>stop</code> stops the connected Motor 393 immediately.

**Usage:**<br>
<code>motor_393.stop()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## set_velocity

```{vexcode}
id: v5_motion_motor393_set_velocity
```

```{vexcode_new}
id: v5_motion_motor393_set_velocity
```

<code>set_velocity</code> tells a Motor 393 how fast to spin. A higher percentage makes the Motor 393 spin faster and a lower percentage makes the Motor 393 spin slower.

Every project begins with each Motor 393 spinning at 50% velocity by default.

**Usage:**<br>
<code>motor_393.set_velocity(value, units)</code>

| Parameter | Description |
|:-:|--|
| <code>velocity</code>   | The velocity to spin with from 0% to 100% when using <code>PERCENT</code>. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code>      |  Optional. The velocity unit:<ul><li><code>PERCENT</code></li><li><code>RPM</code> (default) – Rotations per minute</li><li><code>VelocityUnits.DPS</code> – Degrees per second</li></ul> |

## set_reversed

<code>set_reversed</code> sets the Motor 393 to be reversed so that the <code>FORWARD</code> direction will spin clockwise. This method works the same as setting the <code>reverse</code> parameter to <code>True</code> when constructing a [<code>Motor29</code>](#motor29).

**Usage:**<br>
<code>motor_393.set_reversed(value)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>value</code> | Whether the Motor 393's direction is reversed:<ul><li><code>True</code> — Reverses the Motor 393's direction.</li><li><code>False</code> — Returns the Motor 393's direction to its default.</li></ul> |

## Constructors

Constructors are used to manually create <code>Motor29</code> objects, which are necessary for configuring a Motor Controller 29/Motor 393 outside of VEXcode.

### Motor29

<code>Motor29</code> creates a Motor Controller 29.

**Usage:**<br>
<code>Motor29(port, reverse)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Motor Controller 29 is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>Ports.PORTx</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](../3-wire/expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |
| <code>reverse</code> | Optional. Sets whether the Motor 393's spin should be reversed.<ul><li><code>True</code> – <code>FORWARD</code> will spin clockwise</li><li><code>False</code> (default) – <code>FORWARD</code> will spin counterclockwise</li></ul> |

```python
# Create a Motor Controller 29 in Port A
motor_393 = Motor29(brain.three_wire_port.a)
```