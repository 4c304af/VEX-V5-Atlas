---
title: 3-Wire Expander | VEX V5 - Blocks API
description: Explore the Python API reference for 3-Wire Expanders with VEX V5. Find detailed descriptions for its methods and usages.
---


```{highlight} python
:linenothreshold: 5
```

# 3-Wire Expander

```{contents}
:local: true
```

## Introduction

The **3-Wire Expander** allows the V5 Brain to support more 3-Wire devices by adding 8 extra ports through a single Smart Port connection.

![The VEX V5 3-Wire Expander.](/_static/img/sensing/expander.png)

This page uses <code>expander</code> as the example 3-Wire Expander name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>index</code>](#index) – Returns an [<code>integer</code>](../Logic/Variables.md#integer) based on the Smart Port the 3-Wire Expander is connected to.

**Constructor – Manually initialize a 3-Wire Expander.**
- [<code>Triport</code>](#triport) – Create a 3-Wire Expander.


## index

<code>index</code> returns an [<code>integer</code>](../Logic/Variables.md#integer) based on the Smart Port that the 3-Wire Expander is connected to. For example, if the 3-Wire Expander is connected to Port 1, <code>index</code> will return <code>1</code>.

**Usage:**<br>
<code>expander.index()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## Constructor

Constructors are used to manually create <code>Triport</code> objects, which are necessary for configuring a 3-Wire Expander outside of VEXcode.

### Triport

<code>Triport</code> creates a 3-Wire Expander.

**Usage:**<br>
<code>Triport(smartport)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>smartport</code>    | The Smart Port that the 3-Wire Expander is connected to, written as <code>Ports.PORTx</code> where x is the number of the port.  |

```python
# Create a 3-Wire Expander in Port 10
expander = Triport(Ports.PORT10)
```

> Each <code>Triport</code> object has 8 port attributes (<code>a</code> through <code>h</code>) that represent the ports on the 3-Wire Expander. These can be used in any other 3-Wire device's constructor as an argument for the <code>port</code> parameter.

```python
# Connect a Bumper Switch to the 3-Wire Expander
bumper_expanded_a = Bumper(expander.a)
```
