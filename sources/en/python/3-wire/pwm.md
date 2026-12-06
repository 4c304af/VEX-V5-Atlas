---
title: Pulse Width Modulation (PWM) | VEX V5 - Python API
description: Explore the Python API reference for PWM outputs used with VEX V5. Find detailed descriptions for methods and usages.
---


```{highlight} python
:linenothreshold: 5
```

# Pulse Width Modulation (PWM)

```{contents}
:local: true
```

## Introduction

**Pulse Width Modulation (PWM)** outputs a timed pulse signal from a 3-Wire port, letting the V5 Brain control legacy [motor controllers or servos](../Motion/index.md) by varying the pulse width (duty cycle) every 16 milliseconds (ms).

**Note:** <code>Pwm</code> objects generate a raw RC-style PWM waveform:
- 0% output produces a 1.5 ms pulse.
- 100% output produces a 2.0 ms pulse.
- -100% output produces a 1.0 ms pulse.

This page uses <code>pwm_a</code> as the example PWM output's name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>value</code>](#value) – Returns the PWM output's current value.
- [<code>state</code>](#state) – Sets the PWM output's value.

**Constructor – Manually initialize and configure a PWM output.**
- [<code>Pwm</code>](#pwm) – Create a PWM output.

## value

<code>value</code> returns the PWM output's value from -100 to 100 as a percent.

**Usage:**<br>
<code>pwm_a.value()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |


## state
<code>state</code> sets the state of the PWM output as a percent.

**Usage:**<br>
<code>pwm_a.state(value)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>value</code> | The value to set for the PWM output, from -100 to 100. |

## Constructor

Constructors are used to create <code>Pwm</code> objects, which are necessary for configuring a PWM output.

### Pwm

<code>Pwm</code> creates a PWM output.

**Usage:**<br>
<code>Pwm(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the PWM output is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create a PWM output in Port A
pwm_a = Pwm(brain.three_wire_port.a)
```