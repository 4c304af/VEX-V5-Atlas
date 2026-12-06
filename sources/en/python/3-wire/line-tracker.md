---
title: Line Tracker | VEX V5 - Python API
description: Explore the Python API reference for a Line Tracker used in VEXcode with VEX V5. Find detailed descriptions for its method and usage.
---

```{highlight} python
:linenothreshold: 5
```

# Line Tracker

```{contents}
:local: true
```

## Introduction

The **Line Tracker** is an analog sensor that uses an infrared LED and light sensor to detect the reflectivity of the surface in front of it. It is designed to be mounted under the chassis of a robot so that the robot can follow a pre-marked path.

![The VEX Line Tracker.](/_static/img/sensing/line-tracker.png)

This page uses <code>line_tracker</code> as the example Line Tracker name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>reflectivity</code>](#reflectivity) – Returns an [<code>integer</code>](../Logic/Variables.md#integer) that represents the amount of light reflected from the surface as a percent.

**Constructor – Manually initialize a Line Tracker.**
- [<code>Line</code>](#line) – Create a Line Tracker.

## reflectivity

```{vexcode}
id: 3-wire_line_tracker_reflectivity
```

```{vexcode_new}
id: v5_sensing_line_tracker_reflectivity
```

<code>reflectivity</code> returns an [<code>integer</code>](../Logic/Variables.md#integer) that represents the amount of light reflected from the surface as a percent. This can be used to help a robot follow a pre-marked path.

**Note:**
- 0% reflectivity means the object is very dark.
- 100% reflectivity means the object is very bright.

**Usage:**<br>
<code>line_tracker.reflectivity(units)</code>

| Parameter | Description |
|:-:|--|
| <code>units</code> | Optional. The unit to return the reflectivity with: <code>PERCENT</code> (default). |

## Constructor

Constructors are used to manually create <code>Line</code> objects, which are necessary for configuring a Line Tracker outside of VEXcode.

### Line

<code>Line</code> creates a Line Tracker.

**Usage:**<br>
<code>Line(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Line Tracker is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create a Line Tracker in Port A
line_tracker = Line(brain.three_wire_port.a)
```
