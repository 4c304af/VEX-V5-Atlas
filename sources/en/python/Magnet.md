---
title: Magnet | VEX V5 - Python API
description: Explore the Python API reference for the magnet with V5 Workcell. Find detailed descriptions for methods, parameters, and usage examples to pickup or drop off an object.
---


```{highlight} python
:linenothreshold: 5
```

# Magnet

```{contents}
:local: true
```

## Introduction

The V5 Magnet is only used with the V5 Workcell.

Below is a list of available methods:

**Actions – Interact with the Magnet.**

- [<code>pickup</code>](#pickup) – Activates the Magnet to pick up an object.  
- [<code>drop</code>](#drop) – Deactivates the Magnet to drop an object. 
- [<code>set_power</code>](#set_power) – Sets the power level of the Magnet used to pickup and drop.

**Getters – Return data from  the Magnet.**

- [<code>temperature</code>](#temperature) – Returns the temperature of the Magnet.  
- [<code>installed</code>](#installed) – Checks if the Magnet is connected.  
- [<code>timestamp</code>](#timestamp) – Returns the timestamp of the last received status packet from the Magnet.

**Constructors – Manually initialize and configure the Magnet.**

- [<code>Electromagnet</code>](#electromagnet) – Create  a magnet.

## Actions

### pickup

<code>pickup(duration, units, power)</code> activates the Magnet to pick up an object.

**Usage:**
<code>magnet.pickup(duration, units, power)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>duration</code> | Optional. The duration to activate the Magnet as an integer or float. |
| <code>units</code> | Optional. Units for the duration: <br><ul><li><code>MSEC</code> (Default)</li><li><code>SECONDS</code></li></ul> |
| <code>power</code> | Optional. The power level to set (0 - 100). |

```python
# Set the Magnet to pickup.
magnet.pickup()
```

```python
# Set the Magnet to pickup for 250 milliseconds at
# 90% power.
magnet.pickup(250, MSEC, 90)
```

### drop

<code>drop()</code> deactivates the Magnet to drop an object.

**Usage:**
<code>magnet.drop(duration, units, power)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>duration</code> | Optional. The duration to deactivate the Magnet as an integer or float. |
| <code>units</code> | Optional. Units for the duration: <br><ul><li><code>MSEC</code> (Default)</li><li><code>SECONDS</code></li></ul> |
| <code>power</code> | Optional. The power level to set (0 - 100). |


```python
# Set the Magnet to drop.
magnet.drop()
```

```python
# Set the Magnet to drop for 250 milliseconds at
# 90% power.
magnet.drop(250, MSEC, 90)
```

### set_power

<code>set_power(value)</code> sets the power level of the Magnet used to pickup and drop.

**Usage:**
<code>magnet.set_power(value)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>value</code> | The power level to set (0 - 100). |

```python 
# Set the default power to 80%. 
magnet.set_power(80)
```

## Getters

### temperature

<code>temperature()</code> returns the temperature of the Magnet as a float.

**Usage:**
<code>magnet.temperature(units)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>units</code> | Optional. Units for the temperature : <br><ul><li><code>CELSIUS</code> (Default)</li><li><code>FAHRENHEIT</code></li></ul> |


### installed

<code>installed()</code> returns a Boolean if the Magnet is connected.

- <code>True</code> - The Magnet is connected to the Brain.
- <code>False</code> - The Magnet is not connected to the Brain.

**Usage:**
<code>magnet.installed()</code>

| Parameters | Description |
|:-:|--|
|  | This method has no parameters. |

### timestamp

<code>timestamp()</code> returns an integer as the timestamp of the last received status packet from the Magnet.

**Usage:**
<code>magnet.timestamp()</code>

| Parameters | Description |
|:-:|--|
|  | This method has no parameters. |

## Constructors

Constructors are used to manually create Magnet objects, which are necessary for configuring a Magnet outside of VEXcode.

### Electromagnet

`Electromagnet` creates  a magnet.

**Usage:**
`magnet_1 = Electromagnet(port)`

| Parameter | Description |
|:---------:|:------------|
| <code>port</code>    | Which Smart Port that the magnet is connected to as <code>Ports.PORT</code> followed by the port number, ranging from 1 to 12.|

```python
# Create a Magnet in Port 1.
magnet_1 = Electromagnet(Ports.PORT1)
```