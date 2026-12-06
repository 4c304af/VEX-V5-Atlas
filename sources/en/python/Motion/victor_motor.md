---
title: Victor Motor Controller | VEX V5 - Python API
description: Explore the Python API reference for using a Victor Motor Controller with VEX V5. Find detailed descriptions for its methods, parameters, and usage.
---

```{highlight} python
:linenothreshold: 5
```

# Victor Motor

```{contents}
:local: true
```

## Introduction

The **VEX Victor Motor Controller** is a legacy motor controller that takes a 3-Wire PWM signal from the Brain to control VEXpro/EDR DC motors that can’t plug directly into Smart Ports.

This page uses <code>victor_motor</code> as the example Victor Motor Controller name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>spin</code>](#spin) – Spins a motor forward or reverse until stopped.
- [<code>stop</code>](#stop) – Stops a motor immediately.
- [<code>set_velocity</code>](#set-velocity) – Tells a motor how fast to spin.
- [<code>set_reversed</code>](#set-reversed) – Sets a motor to have its direction be reversed.

**Constructor – Manually initialize a Victor Motor Controller.**
- [<code>MotorVictor</code>](#motorvictor) – Creates a Victor Motor Controller.

## spin

<code>spin</code> rotates a connected motor in a specified direction using the [current motor velocity](#set-velocity).

**Usage:**<br>
<code>victor_motor.spin(direction, velocity, units)</code>

|       Parameters       | Description |
|:---------------------: | :--------------------------------------------------------------------|
| <code>direction</code> | The direction in which to spin the motor: <ul><li><code>FORWARD</code> – By default, this is counterclockwise</li><li><code>REVERSE</code> – By default, this is clockwise</li></ul> |
| <code>velocity</code> | Optional. The velocity to spin with from 0% to 100% when using <code>PERCENT</code>. This can be an <code>integer</code> or decimal (<code>float</code>). If the velocity is not specified or [previously set](#set-velocity), the default velocity is 50%. |
| <code>units</code>  | Optional. The velocity unit:<ul><li><code>PERCENT</code></li><li><code>RPM</code> (default) – Rotations per minute</li><li><code>VelocityUnits.DPS</code> – Degrees per second</li></ul>  |

## stop

<code>stop</code> stops the connected motor immediately.

**Usage:**<br>
<code>victor_motor.stop()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## set_velocity

<code>set_velocity</code> tells a motor how fast to spin. A higher percentage makes the motor spin faster and a lower percentage makes the motor spin slower.

Every project begins with each connected motor spinning at 50% velocity by default.

**Usage:**<br>
<code>victor_motor.set_velocity(value, units)</code>

| Parameter | Description |
|:-:|--|
| <code>velocity</code>   | The velocity to spin with from 0% to 100% when using <code>PERCENT</code>. This can be an <code>integer</code> or decimal (<code>float</code>). |
| <code>units</code>      |  Optional. The velocity unit:<ul><li><code>PERCENT</code></li><li><code>RPM</code> (default) – Rotations per minute</li><li><code>VelocityUnits.DPS</code> – Degrees per second</li></ul> |

### set_reversed

<code>set_reversed</code> sets the motor to be reversed so that the <code>FORWARD</code> direction will spin clockwise. This method works the same as setting the <code>reverse</code> parameter to <code>True</code> when constructing a [<code>MotorVictor</code>](#motorvictor).

**Usage:**<br>
<code>victor_motor.set_reversed(value)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>value</code> | Whether the motor's direction is reversed:<ul><li><code>True</code> — Reverses the motor's direction.</li><li><code>False</code> — Returns the motor's direction to its default.</li></ul> |

## Constructors

Constructors are used to create <code>MotorVictor</code> objects, which are necessary for configuring a Victor Motor Controller.

### MotorVictor

<code>MotorVictor</code> creates a Victor Motor Controller.

**Usage:**<br>
<code>MotorVictor(port, reverse)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Victor Motor Controller is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>Ports.PORTx</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](../3-wire/expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |
| <code>reverse</code> | Optional. Sets whether the motor's spin should be reversed.<ul><li><code>True</code> – <code>FORWARD</code> will spin clockwise</li><li><code>False</code> (default) – <code>FORWARD</code> will spin counterclockwise</li></ul> |

```python
# Create a Victor Motor Controller in Port A
victor_motor = MotorVictor(brain.three_wire_port.a)
```