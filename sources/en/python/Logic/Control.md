---
title: Controls | VEX V5 - Python API
description: Explore the Python API reference for controls with VEX V5. Find detailed descriptions for methods, parameters, and usage examples.
---

```{highlight} python
:linenothreshold: 5
```

# Control

```{contents}
:local: true
```

<!-- Complete
<div class="completeCallout bg-success">
    <h3 class="text-white"><svg xmlns="http://www.w3.org/2000/svg" width="2em" height="2em" viewBox="0 0 24 24"
            fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"
            class="text-white">
            <polyline points="20 6 9 17 4 12"></polyline>
        </svg>
        Complete</h3>
</div> -->

<!-- In Progress
<div class="inProgressCallout bg-warning">
    <h3 class="text-black"><svg class="inline me-2 mb-1 text-lg text-black" width="2em" height="2em" viewBox="0 0 72 72"
            fill="none" xmlns="http://www.w3.org/2000/svg">
            <g clip-path="url(#clip0_40_48064)">
                <path
                    d="M24 27C24 25.3431 25.3431 24 27 24H45C46.6569 24 48 25.3431 48 27C48 28.6569 46.6569 30 45 30H27C25.3431 30 24 28.6569 24 27Z"
                    fill="currentColor"></path>
                <path
                    d="M24 39C24 37.3431 25.3431 36 27 36H39C40.6569 36 42 37.3431 42 39C42 40.6569 40.6569 42 39 42H27C25.3431 42 24 40.6569 24 39Z"
                    fill="currentColor"></path>
                <path fill-rule="evenodd" clip-rule="evenodd"
                    d="M12 18C12 13.0294 16.0294 9 21 9H51C55.9706 9 60 13.0294 60 18V54C60 58.9706 55.9706 63 51 63H21C16.0294 63 12 58.9706 12 54V18ZM21 15H51C52.6569 15 54 16.3431 54 18V54C54 55.6569 52.6569 57 51 57H21C19.3431 57 18 55.6569 18 54V18C18 16.3431 19.3431 15 21 15Z"
                    fill="currentColor"></path>
            </g>
            <defs>
                <clipPath id="clip0_40_48064">
                    <rect width="72" height="72" fill="white"></rect>
                </clipPath>
            </defs>
        </svg>In Progress</h3>
</div> -->

## Introduction

Control in Python lets you tell the robot when to wait, when to repeat actions, how to make decisions, and when to end the project.

Below is a list of available controls, including methods and core Python keywords:

- [<code>wait</code>](#wait) – Pauses the project for a given time.  
- [<code>for</code>](#for) – Repeats code for each item in a sequence.  
- [<code>if</code>](#if) – Runs code if a condition is true.  
- [<code>if/else</code>](#if-else) – Runs different code depending on a condition.  
- [<code>if/elif/else</code>](#if-elif-else) – Checks multiple conditions in order.  
- [<code>while</code>](#while) – Repeats code while a condition is true.  
- [<code>break</code>](#break) – Exits a loop immediately.  
- [<code>program_stop</code>](#program-stop) – Ends the running program.  
- [<code>pass</code>](#pass) – Placeholder used when no action is needed.  


## wait

```{vexcode}
id: v5_control_wait
```

```{vexcode_new}
id: v5_logic_wait
```

<code>wait</code> pauses for a specific amount of time before moving to the next line of code.

**Usage:**<br><code>wait(time, units)</code>

| Parameters | Description                                                  |
|------------|--------------------------------------------------------------|
| <code>time</code> | The amount of time to wait, as a positive whole number or decimal. |
| <code>units</code> | The unit that represents the wait time: <code>MSEC</code> (default) – milliseconds, or <code>SECONDS</code> |

```python
# Turn right for one second
drivetrain.turn(RIGHT)
wait(1, SECONDS)
drivetrain.stop()
```

## for

```{vexcode}
id: v5_control_repeat
```

```{vexcode_new}
id: v5_logic_for_loop
```

<code>for</code> repeats a set of actions a specific number of times. <code>for</code> can be used to loop through items in lists, tuples, dictionaries, sets, strings, or for a specified amount of loops with [<code>range</code>](Variables.md#range).

**Usage:**<br>
```python 
for value in expression_list:
    pass
```

| Components | Description                                                  |
|------------|--------------------------------------------------------------|
| <code>value</code> | A temporary variable that stores the current element in the iteration. |
| <code>expression_list</code> | The collection of elements being looped through (e.g., list, string, range). |

```python
# Move in a square path
for index in range(4):
    drivetrain.drive_for(FORWARD, 100, MM)
    drivetrain.turn_for(RIGHT, 90)
```

## if

```{vexcode}
id: v5_control_if_then
```

```{vexcode_new}
id: v5_logic_if_statement
```

<code>if</code> runs the indented block of code if the condition is <code>True</code>.

**Usage:**
```python
if condition:
    pass
```

| Components | Description                                                  |
|------------|--------------------------------------------------------------|
| <code>condition</code> | An expression or variable that is checked when the statement runs. If it is <code>True</code>, the code inside the <code>if</code> block executes; if it is <code>False</code>, the block is skipped. |

```python
# Turn after the Bumper Switch is pressed
while True:
    if bumper_switch.pressing():
        drivetrain.turn_for(RIGHT, 90)
    wait(0.1, SECONDS)
```

(if-else)=
## if/else

```{vexcode}
id: v5_control_if_then_else
```

```{vexcode_new}
id: v5_logic_if_else_statement
```

<code>if</code> and <code>else</code> determine which indented block of code runs based on whether the condition is <code>True</code> or <code>False</code>.

**Usage:**
```python
if condition:
    pass
else:
    pass
```

| Components | Description                                                  |
|------------|--------------------------------------------------------------|
| <code>condition</code> | An expression or variable that is checked when the statement runs. If it is <code>True</code>, the code inside the <code>if</code> block executes; if it is <code>False</code>, the code inside the <code>else</code> block executes instead. |

```python
# Turn when the Bumper Switch is pressed
while True:
    if bumper_switch.pressing():
        drivetrain.turn(RIGHT)
    else:
        drivetrain.stop()
    wait(0.1, SECONDS)
```

(if-elif-else)=
## if/elif/else

```{vexcode}
id: v5_control_if_elseif_else
```

```{vexcode_new}
id: v5_logic_elseif_statement
```

The <code>if/elif/else</code> structure selects which indented block of code runs based on conditions:

- <code>if</code> runs its block if the condition is <code>True</code>.
- <code>elif</code> checks additional conditions only if all previous conditions are <code>False</code>. Multiple <code>elif</code> statements can be used.
- <code>else</code> runs its block only if none of the previous conditions are <code>True</code>.

**Usage:**
```python
if condition:
    pass
elif condition:
    pass
else:
    pass
```

| Components | Description                                                  |
|------------|--------------------------------------------------------------|
| <code>condition</code> |  An expression or variable that is checked when the statement runs. The first condition that is <code>True</code> determines which block executes; if none are <code>True</code>, the <code>else</code> block runs. |

```python
    # Change the Optical Sensor light while turning
    drivetrain.turn(RIGHT)
    while True:
        if drivetrain.heading() < 120:
            optical_sensor.set_light(LEDStateType.OFF)
        elif drivetrain.heading() < 240:
            optical_sensor.set_light_power(50, PERCENT)
        else:
            optical_sensor.set_light_power(100, PERCENT)
        wait(0.2, SECONDS)
```

## while

```{vexcode}
id: v5_control_while
```

```{vexcode}
id: v5_control_wait_until
```

```{vexcode_new}
id: v5_logic_wait_until
```

```{vexcode_new}
id: v5_logic_while_loop
```

<code>while</code> repeatedly runs code as long as the condition is <code>True</code>. It can also be used like a "forever" by using <code>True</code> as the condition, or a "wait until" by adding <code>not</code> to the condition, as shown in the examples below.

**Usage:**
```python
while condition:
    pass
```

| Components | Description                                                  |
|------------|--------------------------------------------------------------|
| <code>condition</code> | An expression or variable that is checked before each iteration. If it is <code>True</code>, the loop continues; if it is <code>False</code>, the loop stops. |

```python
# Turn when the Bumper Switch is pressed
while True:
    if bumper_switch.pressing():
        drivetrain.turn(RIGHT)
    else:
        drivetrain.stop()
    wait(0.1, SECONDS)
```

```python
# Turn the other direction when the screen is pressed
drivetrain.turn(LEFT)
while not brain.screen.pressing():
    wait(0.2, SECONDS)
drivetrain.turn(RIGHT)
```

## break

```{vexcode}
id: v5_control_break
```

```{vexcode_new}
id: v5_logic_break
```

<code>break</code> exits a loop immediately. <code>break</code> can be used to leave loops that otherwise would loop forever.

```python
# Stop turning after pressing the screen
while True:
    drivetrain.turn(RIGHT)
    if brain.screen.pressing():
        break
    wait(0.2, SECONDS)
drivetrain.stop()
```

## program_stop

```{vexcode}
id: v5_control_stop_project
```

```{vexcode_new}
id: v5_logic_stop_project
```

<code>program_stop</code> ends a running project.

**Usage:**<br><code>brain.program_stop()</code>

| Parameters | Description                                                  |
|------------|--------------------------------------------------------------|
| | This method has no parameters. |

```python
# Stop the project after pressing the screen
while True:
    drivetrain.turn(RIGHT)
    if brain.screen.pressing():
        break
    wait(0.2, SECONDS)
brain.program_stop()
```

## pass

<code>pass</code> is a placeholder for future code and can be used to avoid errors in empty loops, conditionals, and functions.

```python
if condition:
    pass
```
```python
def function():
    pass
```