---
title: Digital Out | VEX V5 - Python API
description: Explore the Python API reference for controlling Digital Out devices used in VEXcode with VEX V5. Find detailed descriptions for its method and usage.
---

```{highlight} python
:linenothreshold: 5
```

# Digital Out

```{contents}
:local: true
```

## Introduction


The **Digital Out** 3-Wire device allows the V5 Brain to send a digital signal to an external component such as an LED, relay, or other electronic device. It can send a high signal (5 volts) or a low signal (0 volts).

This page uses <code>dig_out</code> as the example Digital Out device name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>set</code>](#set) – Sets the signal level of a 3-Wire Digital Out port to high or low.

**Constructor – Manually initialize and configure a Digital Out device.**
- [<code>DigitalOut</code>](#digitalout) – Create a Digital Out device.

## set

```{vexcode}
id: 3-wire_digital_out_set
```

```{vexcode_new}
id: v5_sensing_digital_out_set
```

<code>set</code> sets the signal level of the selected 3-Wire Port.

**Usage:**<br>
<code>dig_out.set(boolean)</code>

| Parameter | Description |
|:-:|--|
| <code>boolean</code> | Whether to send a high or low signal: <code>True</code> sends a high signal (5V), and <code>False</code> sends a low signal (0V). |

```python
# Send out a low signal from dig_out
dig_out.set(False)
```

## Constructor

Constructors are used to manually create <code>DigitalOut</code> objects, which are necessary for configuring a Digital Out device outside of VEXcode.

### DigitalOut

<code>DigitalOut</code> creates a Digital Out device.

**Usage:**<br>
<code>DigitalOut(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Digital Out device is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create a Digital Out device in Port A
dig_out = DigitalOut(brain.three_wire_port.a)
```
