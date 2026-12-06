---
title: LED Indicator | VEX V5 - Python API
description: Explore the Python API reference for LED Indicators used in VEXcode with VEX V5. Find detailed descriptions for its methods and usages.
---


```{highlight} python
:linenothreshold: 5
```

# LED Indicator

```{contents}
:local: true
```

## Introduction

The **LED Indicator** allows the V5 Brain to turn a connected light-emitting diode (LED) on or off using a 3-Wire Port.

![The green VEX V5 LED indicator.](/_static/img/sensing/led.png)

This page uses <code>led_a</code> as the example LED Indicator name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>on</code>](#on) – Turns the specified LED Indicator on.
- [<code>off</code>](#off) – Turns the specified LED Indicator off.

**Constructor – Manually initialize an LED Indicator.**
- [<code>Led</code>](#led) – Create an LED Indicator.

## on

```{vexcode}
id: 3-wire_led_on
```

```{vexcode_new}
id: v5_looks_led_on
```

<code>on</code> turns the specified LED Indicator on.

**Usage:**<br>
<code>led_a.on()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## off

```{vexcode}
id: 3-wire_led_off
```

```{vexcode_new}
id: v5_looks_led_off
```

<code>off</code> turns the specified LED Indicator off.

**Usage:**<br>
<code>led_a.off()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## Constructor

Constructors are used to manually create <code>Led</code> objects, which are necessary for configuring an LED Indicator outside of VEXcode.

### Led

<code>Led</code> creates an LED Indicator.

**Usage:**<br>
<code>Led(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the LED Indicator is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create an LED Indicator in Port A
led_a = Led(brain.three_wire_port.a)
```