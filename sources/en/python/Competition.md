---
title: Competition | VEX V5 - Python API
description: Explore the Python API reference for the Competition with V5 Brain. Find detailed descriptions for methods, parameters, and usage examples to prepare for the VEX V5 Robotics Competition.
---


```{highlight} python
:linenothreshold: 5
```

# Competition

```{contents}
:local: true
```

## Introduction

The Competition class is used with the Field Control System during VEX Robotics Competitions using the V5 system. For more information about the Competition Template that uses the information on this page and how it applies to competition, read the [Using the Python Competition Template in VEXcode V5](https://kb.vex.com/hc/en-us/articles/13627224078484-Using-the-Python-Competition-Template-in-VEXcode-V5).

Below is a list of available methods:

**Constructor**
- [<code>Competition</code>](#competition) – Creates the Competition Control.

**Getters**
- [<code>is_enabled</code>](#is-enabled) – Checks if the competition is enabled or disabled.
- [<code>is_driver_control</code>](#is-driver-control) – Checks if the competition is in driver control mode.
- [<code>is_autonomous</code>](#is-autonomous) – Checks if the competition is in autonomous mode.
- [<code>is_competition_switch</code>](#is-competition-switch) – Checks if the competition switch is connected.
- [<code>is_field_control</code>](#is-field-control) – Checks if the Field Control System is connected.

## Constructor

### Competition

```{vexcode_new}
id: v5_events_when_autonomous
```

```{vexcode_new}
id: v5_events_when_driver
```

```{vexcode_new}
id: v5_events_competition
```

`Competition` creates the Competition Control. In VEXcode V5, the default function name for driver control is `driver_control` and for autonomous is `autonomous`.

**Usage:**

<code>Competition(driver_control, autonomous)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>driver_control</code>    | A previously defined function called as a thread when the driver control period starts.  |
| <code>autonomous</code>    | A previously defined function called as a thread when the autonomous control period starts.   |

```python
# Define a function "driver_control".
def driver_control()
    brain.screen.print("Driver called")

# Define a function "autonomous".
def autonomous()
    brain.screen.print("Autonomous called")

# Construct a Competition Control object "competition"
# with the Competition class.
competition = Competition(driver_control, autonomous)
```

## Getters

### is_enabled

<code>is_enabled</code> checks if the state of the competition is enabled or disabled.

- <code>True</code> if the competition is enabled.
- <code>False</code> if the competition is disabled.

**Usage:**

<code>competition.is_enabled()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

### is_driver_control

<code>is_driver_control</code> checks if the state of the competition is driver control.

- <code>True</code> if the competition is in driver control mode. 
- <code>False</code> if the competition is not in driver control mode.

**Usage:**

<code>competition.is_driver_control()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

### is_autonomous

<code>is_autonomous</code> checks if the state of the competition is autonomous.

- <code>True</code> if the competition is in autonomous mode. 
- <code>False</code> if the competition is not in autonomous mode.

**Usage:**

<code>competition.is_autonomous()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

### is_competition_switch

<code>is_competition_switch</code> checks if the competition switch is connected.

- <code>True</code> if the competition switch is connected. 
- <code>False</code> if it is not connected.

**Usage:**

<code>competition.is_competition_switch()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

### is_field_control

<code>is_field_control</code> checks if the field control system is connected.

- <code>True</code> if the field control system is connected. 
- <code>False</code> if it is not connected.

**Usage:**

<code>competition.is_field_control()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |
