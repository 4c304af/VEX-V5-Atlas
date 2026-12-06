---
title: Brain | VEX V5 - Python API
description: Explore the Python API reference for the V5 Brain used in VEXcode with VEX V5. Find links to its properties and available methods and usages.
---

# Brain

```{contents}
:local: true
```

## Introduction

A VEX V5 Brain runs and manages all code in a project. It provides five main properties you can use in your code, including reading data from the V5 Robot Battery, using the touchscreen, accessing an inserted SD card, tracking time with a built-in timer, and interacting with devices connected to the 3-Wire ports.

Below is a list of available properties:
- [<code>battery</code>](Sensing/Battery.md) – Provides access to information about the V5 Robot Battery, such as voltage, current, and charge level.
- [<code>screen</code>](Screen.md) – Allows drawing, printing, and interacting with the V5 Brain’s touchscreen.
- [<code>sdcard</code>](SDcard.md) – Enables reading from and writing to files stored on an SD card inserted into the Brain.
- [<code>timer</code>](Logic/Timer.md) – Provides access to the Brain’s internal timer for measuring elapsed time during projects.
- <code>three_wire_port</code> - Provides access to 3-Wire devices connected to the V5 Brain's 3-Wire Ports. Each port is identified by a letter (<code>a</code> through <code>h</code>).

This page uses <code>brain</code> as the example V5 Brain name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>program_stop</code>](#program-stop) – Immediately stops the currently running project.

**Constructor – Manually initialize a V5 Brain.**
- [<code>Brain</code>](#brain-1) – Creates a V5 Brain. 

**Note:** A Brain is automatically created at the start of each VEXcode V5 project.

## program_stop

<code>program_stop</code> immediately stops the currently running project.

**Usage:**<br>
<code>brain.program_stop()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## Constructor

Constructors are used to manually create <code>Brain</code> objects, which are necessary for configuring a V5 Brain outside of VEXcode.

### Brain

<code>Brain</code> creates a Brain.

**Usage:**<br>
<code>Brain()</code>

| Parameters | Description |
|:-|--|
|  | This constructor has no parameters. |

```python
# Create a Brain
brain = Brain()
```