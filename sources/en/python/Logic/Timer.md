---
title: Timer - Brain | VEX V5 - Python API
description: Learn about the Python Brain timer functionality for VEX V5. Explore timer attributes such as time() and reset(), and understand how to use them for efficient VEXcode programming.
---

```{highlight} python
:linenothreshold: 5
```

# Timer

```{contents}
:local: true
```

## Introduction

The Timer in VEX V5 allows you to track elapsed time and perform actions based on time intervals. It can be used to measure how long something takes or reset for new timing operations.

This page uses <code>brain.timer</code> as Brain Timer. You can also construct a <code>Timer</code> object to create a new timer and replace it with your own configured name as needed.

Below is a list of all methods:

**Methods – Control and interact with the Brain's timer.**
- [<code>clear</code>](#clear) – Resets the timer to zero.
- [<code>time</code>](#time) – Returns how much time has passed.
- [<code>event</code>](#event) – Registers a function to be called after a specified number of milliseconds.

**Constructor – Create additional timers.**
- [<code>Timer</code>](#timer-1) – Creates an additional timer.

## clear

```{vexcode}
id: v5_timer_reset
```

```{vexcode_new}
id: v5_logic_timer_reset
```

<code>clear</code> sets the timer to zero. This can be used to time additional sections of code within the same project.

**Usage:**<br>
<code>brain.timer.clear()</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| | This method has no parameters. |

```python
# Reset the timer when the Bumper Switch is pressed
while True:
    print("\033[2J")
    print(brain.timer.time(SECONDS))
    wait(50, MSEC)
    if bumper_switch.pressing():
        brain.timer.clear()
```

## time

```{vexcode}
id: v5_timer_value
```

```{vexcode_new}
id: v5_logic_timer_time
```

<code>time</code> returns the time since the timer was last reset as a decimal. The timer is automatically reset at the start of a project.

**Usage:**<br>
<code>brain.timer.time(units)</code>

| Parameters | Description |
| :----------------: | -------------------------------------- |
| <code>units</code> | The unit that represents the time: <code>MSEC</code> (default) – milliseconds, or <code>SECONDS</code> |

```python
# Display the time until the Bumper Switch is pressed
while True:
    print("\033[2J")
    print(brain.timer.time(SECONDS))
    wait(50, MSEC)
    if bumper_switch.pressing():
        brain.timer.clear()
```

## event

```{vexcode}
id: v5_timer_when_timer
```

```{vexcode_new}
id: v5_logic_timer_event
```

<code>event</code> calls a function after a specified amount of time passes.

**Usage:**<br>
<code>brain.timer.event(callback, delay, arg)</code>

| Parameters | Description |
|:-:|--|
| <code>callback</code> | A function to execute when the timer event occurs. |
| <code>delay</code> | The delay before the function is called, in milliseconds. |
| <code>arg</code> | Optional. A tuple containing arguments to pass to the callback function. See [Using Functions with Parameters](./Functions.md#functions-with-parameters) for more information.|    

```python
def timer_event():
    drivetrain.drive_for(FORWARD, 200, MM)

# Drive forward after a 5000 millisecond delay
brain.timer.event(timer_event, 5000)
```


## Constructors

### Timer

<code>Timer</code> creates a new timer. A <code>Timer</code> object will immediately begin counting the moment it is created and will work with all <code>timer</code> methods.

**Usage:**<br>
<code>Timer</code>

| Parameters | Description |
|:-|--|
|  | This constructor has no parameters. |

```python
# Create a Timer
timer = Timer()
```
