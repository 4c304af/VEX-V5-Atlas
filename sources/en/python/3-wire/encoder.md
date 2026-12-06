---
title: Encoder | VEX V5 - Python API
description: Explore the Python API reference for an Optical Shaft Encoder used in VEXcode with VEX V5. Find detailed descriptions for its methods and usages.
---

```{highlight} python
:linenothreshold: 5
```

# Encoder

```{contents}
:local: true
```

## Introduction

The **Optical Shaft Encoder** measures the rotational position and speed of a shaft. It uses internal optical sensors to detect how far and how fast the shaft turns, making it useful for tracking wheel rotation, arm position, or other mechanisms.

![The VEX Optical Shaft Encoder.](/_static/img/sensing/encoder_1.png)

This page uses <code>encoder_a</code> as the example Optical Shaft Encoder name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>set_position</code>](#set-position) – Sets the encoder’s current position to a specific value.
- [<code>reset_position</code>](#reset-position) – Sets the encoder’s current position to 0.
- [<code>position</code>](#position) – Returns how far the encoder has rotated.
- [<code>velocity</code>](#velocity) – Returns the current rotational velocity of the encoder.

**Constructor – Manually initialize and configure an Optical Shaft Encoder.**
- [<code>Encoder</code>](#encoder-1) – Create an Optical Shaft Encoder.

## set_position

```{vexcode}
id: 3-wire_encoder_set_position
```

```{vexcode_new}
id: v5_sensing_encoder_set_position
```

<code>set_position</code> sets the encoder’s current position to a specified value. This can be used to manually set the tracked position without rotating a motor or other mechanism.

**Usage:**<br>
<code>encoder_a.set_position(position, units)</code>

| Parameter | Description |
|:-:|--|
| <code>position</code> | The encoder's position to set as a number. |
| <code>units</code> | Optional. The unit to set the position with: <code>DEGREES</code> (default) or <code>TURNS</code>. |

```python
# Set the encoder's position to 3 turns
encoder_a.set_position(3, TURNS)
```

## reset_position

<code>reset_position</code> sets the encoder’s current position to 0.

**Usage:**<br>
<code>encoder_a.reset_position()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## position

```{vexcode}
id: v5_3-wire_encoder_position
```

```{vexcode_new}
id: v5_sensing_encoder_position
```

<code>position</code> returns how far the shaft connected to the encoder has rotated.

**Usage:**<br>
<code>encoder_a.position(units)</code>

| Parameters | Description |
|:-|--|
| <code>units</code> | Optional. The unit to return the position with: <code>DEGREES</code> (default) returns an [<code>integer</code>](../Logic/Variables.md#integer). <code>TURNS</code> returns a decimal [<code>float</code>](../Logic/Variables.md#float).  |

## velocity

```{vexcode}
id: 3-wire_encoder_velocity
```

```{vexcode_new}
id: v5_sensing_encoder_velocity
```

<code>velocity</code> returns the rotational velocity of the encoder as a decimal [<code>float</code>](../Logic/Variables.md#float).

**Usage:**<br>
<code>encoder_a.velocity(units)</code>

| Parameter | Description |
|:-:|--|
| <code>units</code> | Optional. The unit to return the velocity with: <code>RPM</code> (default),  rotations per minute, or <code>VelocityUnits.DPS</code>, degrees per second.  |

## Constructor

Constructors are used to manually create <code>Encoder</code> objects, which are necessary for configuring an Optical Shaft Encoder outside of VEXcode.

### Encoder

<code>Encoder</code> creates an Optical Shaft Encoder.

**Usage:**<br>
<code>Encoder(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    |  The first of the two 3-Wire Ports that the Optical Shaft Encoder is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>Ports.PORTx</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |


```python
# Create an Optical Shaft Encoder in Port A and B
encoder_a = Encoder(brain.three_wire_port.a)
```
