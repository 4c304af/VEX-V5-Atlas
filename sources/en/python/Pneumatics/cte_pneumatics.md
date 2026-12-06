---
title: CTE Pneumatics | VEX V5 - Python API
description: Explore our Python Pneumatic tutorial for VEX V5, including initializing the Pneumatic Class and understanding its methods like extend(), retract(), and others.
---

```{highlight} python
:linenothreshold: 5
```

# CTE Pneumatics

```{contents}
:local: true
```

## Introduction

**CTE Pneumatic commands will only work with the CTE Pneumatic parts. You will need to manually import the CTE module in order for this to work:**

```python
from cte import *
```

The VEX V5 Brain can control the **CTE Pneumatic system** using methods from the <code>Pneumatic</code> class. These methods allow the Brain to control the pneumatic pump and extend or retract pneumatic cylinders.

This page uses <code>cte_pneumatic</code> as the example CTE Pneumatics name. Replace it with your own configured name as needed.

Below is a list of available methods:

**Actions – Control pneumatic cylinders and the pneumatic pump.**
- [<code>extend</code>](#extend) – Extends a pneumatic cylinder.
- [<code>retract</code>](#retract) – Retracts a pneumatic cylinder.
- [<code>pump_on</code>](#pump_on) – Turns the pneumatic pump on.
- [<code>pump_off</code>](#pump_off) – Turns the pneumatic pump off.

**Setters – Turn the pneumatic pump on or off.**
- [<code>pump</code>](#pump) – Turns the pneumatic pump on or off.

**Constructors – Manually initialize and configure the CTE Pneumatic Solenoid.**
- [<code>Pneumatic</code>](#pneumatic) – Create a CTE Pneumatic Solenoid.

## Actions

### extend

<code>extend</code> extends a pneumatic cylinder.

**Usage:**<br>
<code>cte_pneumatic.extend(cylinder)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>cylinder</code> | The cylinder to extend: <ul><li><code>CYLINDER1</code> </li><li><code>CYLINDER2</code></li><li><code>CYLINDER3</code></li><li><code>CYLINDER4</code></li><li><code>CYLINDERALL</code> – All 4 cylinders</li><ul> |

### retract

<code>retract</code> retracts a pneumatic cylinder.

**Usage:**<br>
<code>cte_pneumatic.retract(cylinder)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>cylinder</code> | The cylinder to retract: <ul><li><code>CYLINDER1</code> </li><li><code>CYLINDER2</code></li><li><code>CYLINDER3</code></li><li><code>CYLINDER4</code></li><li><code>CYLINDERALL</code> – All 4 cylinders</li><ul> |

### pump_on

<code>pump_on</code> turns the pneumatic pump on.

**Usage:** <br>
<code>cte_pneumatic.pump_on()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

### pump_off

<code>pump_off</code> turns the pneumatic pump off.

**Usage:**

<code>cte_pneumatic.pump_off()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

## Setters

### pump

<code>pump</code> turns the pneumatic pump on or off.

**Usage:**

<code>cte_pneumatic.pump(state)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>state</code> | The state to set: <code>True</code> turns the pneumatic pump on, and <code>False</code> turns the pneumatic pump off. |

## Constructors

Constructors are used to manually create <code>Pneumatic</code> objects, which are necessary for configuring a CTE Pneumatic Solenoid.

### Pneumatic

<code>Pneumatic</code> creates a CTE Pneumatic Solenoid.

**Usage:**<br>
<code>Pneumatic(smartport)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>smartport</code>    | The Smart Port that the CTE Pneumatic Solenoid is connected to, written as <code>Ports.PORTx</code> where x is the number of the port.  |

```python
from cte import *

# Create a CTE Pneumatic Solenoid in Port 1
cte_pneumatic = Pneumatic(Ports.PORT1)
```
