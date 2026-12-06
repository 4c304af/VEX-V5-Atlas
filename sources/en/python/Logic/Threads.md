---
title: Threads | VEX V5 - Python API
description: Explore the Python API reference for threads with VEX V5. Find detailed descriptions for thread functions, usage, and examples.
---


```{highlight} python
:linenothreshold: 5
```

# Threads

```{contents}
:local: true
```

## Introduction

Threads allow a robot to run multiple tasks simultaneously within the same program. They enable multitasking, letting the robot perform independent actions at the same time.

**Note:** You must [first define a function](Functions.md) to use it with a thread.

**Constructor – Create and start new threads.**  
- [<code>Thread</code>](#thread) – Starts a new thread that runs the specified function in parallel with the main program.

**Action – Control running threads.**  
- [<code>stop</code>](#stop) – Stops a thread manually, useful for halting background behavior.

## Constructor

### Thread

```{vexcode_new}
id: v5_logic_thread
```

<code>Thread</code> creates and starts a thread. When you create a thread, you can name it to stop it when it is no longer needed.

**Usage:**

<code>my_thread = Thread(my_function)</code>

| Parameters  | Description     |
|:---------: | :---------------------------|
| <code>my_thread</code>  | Optional. A name for the new thread.  |
| <code>my_function</code>  | The name of a previously defined [function](Functions.md).   |

**Note:** A function must **always be defined *before*** it is called.

```python
# Drive forward while blinking screen
def blink_screen():
    while True:
        brain.screen.clear_screen(Color.RED)
        wait(0.5, SECONDS)
        brain.screen.clear_screen()
        wait(0.5, SECONDS)

blink_screen_thread = Thread(blink_screen)
drivetrain.drive(FORWARD)
```

```python
# Run multiple threads simultaneously
# Turn right, blink screen at once
def blink_screen():
    while True:
        brain.screen.clear_screen(Color.RED)
        wait(0.5, SECONDS)
        brain.screen.clear_screen()
        wait(0.5, SECONDS)

def turning():
    drivetrain.turn(RIGHT)

blink_screen_thread = Thread(blink_screen)
turning_thread = Thread(turning)
```
## Action

### stop

<code>stop</code> stops a thread manually, which is useful when a task is no longer needed or when a program needs to reset threads. Once a thread is stopped, it cannot be restarted. To run it again, you must create a new thread using [Thread](#thread).

**Usage:**

<code>my_thread.stop()</code>

| Parameters | Description |
|:-|--|
| <code>my_thread</code>  | A previously started thread object. This is the name assigned when the thread was created using <code>Thread</code>.  |

```python
"""
Run multiple threads simultaneously
Turn right, play a sound and display heading at once
Stop playing sounds after 2 seconds
"""
def lights():
    while True:
        optical_sensor.set_light(LEDStateType.ON)
        wait(0.5, SECONDS)
        optical_sensor.set_light(LEDStateType.OFF)
        wait(0.5, SECONDS)

def display_heading():
    while True:
        brain.screen.clear_row()
        brain.screen.set_cursor(1, 1)
        brain.screen.print("Heading: {}".format(drivetrain.heading(DEGREES)))
        wait(50, MSEC)

lights_thread = Thread(lights)     
display_heading_thread = Thread(display_heading)
drivetrain.turn(RIGHT)

wait(2, SECONDS)
lights_thread.stop()
```