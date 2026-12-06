---
title: Addressable LED | VEX V5 - Python API
description: Explore the Python API reference for Addressable LED strips used with VEX V5. Find detailed descriptions for methods and usages.
---

```{highlight} python
:linenothreshold: 5
```

# Addressable LED

```{contents}
:local: true
```

## Introduction

An **Addressable LED** is a programmable RGB LED strip device that connects to a 3-Wire port and lets you control individual LEDs (such as WS2812/“NeoPixel” style) to display custom colors and patterns.

This page uses <code>address_led</code> as the example Addressable LED's name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>set</code>](#set) – Sets the Addressable LED strip's colors.
- [<code>clear</code>](#clear) – Turns the whole Addressable LED strip off.

**Constructor – Manually initialize and configure an Addressable LED.**
- [<code>AddressableLed</code>](#addressableled) – Create an Addressable LED.

### set
<code>set</code> sets the Addressable LED strip to provided values.

**Usage:**<br>
<code>address_led.set(data, offset)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>data</code> | A [<code>list</code>](../Logic/Variables.md#list) of [<code>Color</code>](../Logic/Color_objects.md#creating-a-custom-color) values. This includes [predefined colors](../Logic/Color_objects.md#predefined-color), [hexadecimal integers](../Logic/Color_objects.md#hexadecimal-integer), and [web colors](../Logic/Color_objects.md#web-color). |
| <code>offset</code> | Optional. The index of LED to start at, starting at 0. |

```python
# Create a sequence of colors: Red, Green, Blue
color_list = [Color(0xFF0000), Color(0x00FF00), Color(0x0000FF)]

# Set the Addressable LED to the color_list sequence
address_led.set(color_list)
```

### clear
<code>clear</code> turns the whole Addressable LED strip off.

**Usage:**<br>
<code>address_led.clear()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## Constructor

Constructors are used to create <code>AddressableLed</code> objects, which are necessary for configuring an Addressable LED.

### AddressableLed

<code>AddressableLed</code> creates an Addressable LED.

**Usage:**<br>
<code>AddressableLed(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Addressable LED strip is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create an Addressable LED in Port A
address_led = AddressableLed(brain.three_wire_port.a)
```
