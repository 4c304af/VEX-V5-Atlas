---
title: Range Finder | VEX V5 - Python API
description: Explore the Python API reference for a Range Finder used in VEXcode with VEX V5. Find detailed descriptions for its methods and usages.
---


```{highlight} python
:linenothreshold: 5
```

# Range Finder

```{contents}
:local: true
```

## Introduction

The **Ultrasonic Range Finder** measures the distance to the nearest object using sound waves. It works by sending out an ultrasonic pulse and measuring how long it takes for the sound to bounce back.

![The VEX V5 Range Finder.](/_static/img/sensing/range_finder.png)

This page uses <code>range_finder</code> as the example Range Finder name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>found_object</code>](#found-object) – Returns whether the Range Finder detects an object.
- [<code>distance</code>](#distance) – Returns the distance between the Range Finder and the nearest detected object.

**Constructors – Manually initialize a Range Finder.**
- [<code>Sonar</code>](#sonar) – Create a Range Finder.

## found_object

```{vexcode}
id: 3-wire_range_finder_found_object
```

```{vexcode_new}
id: v5_sensing_range_finder_found_object
```

<code>found_object</code> returns a [<code>Boolean</code>](../Logic/Variables.md#boolean) indicating whether the Range Finder detects an object within its field of view.
- <code>True</code> – The Range Finder is detecting an object.
- <code>False</code> – The Range Finder is not detecting an object.

**Usage:**<br>
<code>range_finder.found_object()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |


## distance

```{vexcode}
id: 3-wire_range_finder_distance
```

```{vexcode_new}
id: v5_sensing_range_finder_distance
```

<code>distance</code> returns the measured distance to the nearest object detected by the sensor as a decimal [<code>float</code>](../Logic/Variables.md#float).

**Usage:**<br>
<code>range_finder.distance(units)</code>

| Parameter | Description |
|:-:|--|
| <code>units</code> | The unit that will represent the distance: <code>MM</code>, millimeters, or <code>INCHES</code>. |

## Constructors

Constructors are used to manually create <code>Sonar</code> objects, which are necessary for configuring Range Finders outside of VEXcode.

### Sonar

<code>Sonar</code> creates a Range Finder.

**Usage:**<br>
<code>Sonar(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the Range Finder is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>brain.three_wire_port.x</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create a Range Finder in Port A
range_finder = Sonar(brain.three_wire_port.a)
```
