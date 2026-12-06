---
title: Events | VEX V5 - Python API
description: Explore the Python API reference for handling events with VEX V5. Find detailed descriptions for creating, triggering, and managing events with examples.
---

```{highlight} python
:linenothreshold: 5
```

# Events

```{contents}
:local: true
```

## Introduction

Events allow you to run functions in parallel. Instead of calling functions sequentially, you can register multiple functions to an event and trigger them all at once. Each registered function runs in its own thread, enabling your robot to perform multiple tasks simultaneously—like displaying values on the screen while driving.

In order to create and then use an Event, follow these steps in order:

1. Create the event with [<code>Event</code>](#create-an-event).
2. Register a function to trigger when the <code>Event</code> is broadcast by calling the [<code>event</code> object](#register-functions-to-an-event) with the function as an argument.
3. Broadcast an <code>Event</code>:
    - [<code>broadcast</code>](#broadcast) – Triggers all registered functions in an event object to run concurrently.  
    - [<code>broadcast_and_wait</code>](#broadcast-and-wait) – Triggers all registered functions in an event object and waits for them to finish before continuing.  


## Create an Event

```{vexcode}
id: v5_events_new_event
```

```{vexcode_new}
id: v5_events_new_event
```

<code>Event</code> creates an event object that manages function execution in separate threads.

**Usage:**<br>
<code>Event()</code>

| Parameter | Description |
|:---------:|------------|
|  | This constructor has no parameters. |

```python
def move_square():
    for index in range(4):
        drivetrain.drive_for(FORWARD, 150)
        drivetrain.turn_for(RIGHT, 90)

# *** Creating the move_event Event ***
move_event = Event()

# Register move_square to move_event
move_event(move_square)

# Call all functions registered to move_event
move_event.broadcast()
```


## Register Functions to an Event

When you register a function to an event, it will execute in a separate thread when the event is broadcast.

```{vexcode}
id: v5_events_callback
```

```{vexcode_new}
id: v5_events_callback
```

**Usage:**<br>
<code>event(callback, args)</code>

| Parameter | Description |
|:---------:|-------------|
| <code>event</code>   | The name of the previously created event object. |
| <code>callback</code> | A previously defined function to execute when the event is broadcast. |
| <code>args</code>    | Optional. A [tuple](Variables.md#tuple) of arguments to pass to the callback function. |

```python
def move_square():
    for index in range(4):
        drivetrain.drive_for(FORWARD, 150)
        drivetrain.turn_for(RIGHT, 90)

# Creating the move_event Event
move_event = Event()

# *** Register move_square to move_event ***
move_event(move_square)

# Call all functions registered to move_event
move_event.broadcast()
```

## Broadcast an Event


### broadcast

```{vexcode}
id: v5_events_broadcast
```

```{vexcode_new}
id: v5_events_broadcast
```

<code>broadcast</code> triggers an event, starting all registered functions in separate threads. This method does not pause execution of any subsequent functions.

**Usage:**<br>
<code>event.broadcast()</code>


| Parameter | Description |
|:---------:|------------|
| <code>event</code>    | The name of the previously created event object. |

```python
# Build Used: Super Code Base 2.0
def move_square():
    for index in range(4):
        drivetrain.drive_for(FORWARD, 150)
        drivetrain.turn_for(RIGHT, 90)

move_event = Event()
move_event(move_square)
# Broadcasting the move_event Event
move_event.broadcast()
optical_sensor.set_light_power(100, PERCENT)
```

### broadcast_and_wait

```{vexcode}
id: v5_events_broadcast_and_wait
```

```{vexcode_new}
id: v5_events_broadcast_and_wait
```

<code>broadcast_and_wait</code> starts an event but waits for all registered functions to finish before continuing with subsequent functions.

**Usage:**<br>
<code>event.broadcast_and_wait()</code>

| Parameter | Description |
|:---------:|------------|
| <code>event</code>    | The name of the previously created event object. |

```python
def move_square():
    for index in range(4):
        drivetrain.drive_for(FORWARD, 150)
        drivetrain.turn_for(RIGHT, 90)

# Set up and call the move_square event
move_event = Event()
move_event(move_square)
# Broadcast the move_event Event and wait
move_event.broadcast_and_wait()
optical_sensor.set_light_power(100, PERCENT)
```
