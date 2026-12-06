---
title: V5 Pneumatics | VEX V5 - Python API
description: Explore our Python Pneumatics tutorial for VEX V5, including initializing the Pneumatic Class and understanding its methods like open and close.
---

```{highlight} python
:linenothreshold: 5
```

# V5 Pneumatics

```{contents}
:local: true
```

## Introduction

The VEX V5 Brain can control a **V5 Pneumatics system** using methods from the <code>Pneumatics</code> class. These methods allow the Brain to open or close the system, extending or retracting pneumatic cylinders.

**You will need to manually construct the class in order for this to work.**

This page uses <code>v5_pneumatic</code> as the example V5 Pneumatics name. Replace it with your own configured name as needed.

Below is a list of available methods:

**Actions – Control pneumatic cylinders.**
- [<code>open</code>](#open) – Extend a cylinder.
- [<code>close</code>](#close) – Retract a cylinder.


**Constructors – Manually initialize and configure V5 Pneumatic Solenoid.**
- [<code>Pneumatics</code>](#pneumatics) – Creates a V5 Pneumatics Solenoid.

## Actions

### open

<code>open</code> extends a cylinder.

**Usage:**

<code>v5_pneumatic.open()</code>


| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

```python
# Extend the first cylinder
v5_pneumatic.open()

# Wait 2 seconds
wait(2, SECONDS)

# Retract the first cylinder
v5_pneumatic.close()
```

### close

<code>close</code> retracts a cylinder.

**Usage:**<br>
<code>v5_pneumatic.close()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

```python
# Extend the first cylinder
v5_pneumatic.open()

# Wait 2 seconds
wait(2, SECONDS)

# Retract the first cylinder
v5_pneumatic.close()
```

## Constructors

Constructors are used to manually create <code>Pneumatics</code> objects, which are necessary for configuring a V5 Pneumatic Solenoid.

### Pneumatics

<code>Pneumatics</code> creates a V5 Pneumatics Solenoid.

**Usage:**<br>
<code>Pneumatics(port)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | The 3-Wire Port that the V5 Pneumatic Solenoid is connected to:<ul><li>On the [V5 Brain](../Brain.md) – <code>Ports.PORTx</code> where x is the number of the port.</code></li><li>On a [3-Wire Expander](../3-wire/expander.md) – <code>expander.a</code> where <code>expander</code> is the name of the expander instance.</li></ul> |

```python
# Create a V5 Pneumatic Solenoid in Port A
v5_pneumatic = Pneumatics(brain.three_wire_port.a)
```
