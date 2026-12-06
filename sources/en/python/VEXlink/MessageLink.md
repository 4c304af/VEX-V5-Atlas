---
title: MessageLink | VEX V5 - Python API
description: Explore the Python API reference for using MessageLink with VEX V5. Find detailed descriptions for its methods, parameters, and usages.
---

```{highlight} python
:linenothreshold: 5
```

# MessageLink

```{contents}
:local: true
```

## Introduction

MessageLink lets two V5 Brains communicate by sending short string messages with optional small data. It’s designed for robot-to-robot coordination — like starting routines, sharing sensor results, or triggering behaviors on another robot.

Every usage of [<code>send</code>](#send) adds a message to the linked V5 Brain’s queue, and the queue is read first-in, first-out (FIFO). If multiple messages are sent before the other V5 Brain uses [<code>receive</code>](#receive), they will be stored and returned one at a time in the order they were sent. Because messages can queue, repeatedly sending the same status every loop may create backlog; for time-critical logic, send only when values change.

**Important:** Both robots must be running projects that use <code>MessageLink</code> at the same time, or no messages will be sent/received.

This page uses <code>link</code> as the example <code>MessageLink</code> name. Replace it with your own configured name as needed.

Below is a list of available methods:
+ [<code>is_linked</code>](#is-linked) – Returns whether this Brain is actively connected to its paired Brain.
+ [<code>send</code>](#send) – Sends a message to the paired Brain.
+ [<code>receive</code>](#receive) – Waits for and returns the next incoming message.
+ [<code>received</code>](#received) – Registers a function to be called whenever a new message is received.

## Create a Link

Create a MessageLink on both V5 Brains to establish a communication channel between them—either wirelessly with V5 Robot Radios or through a wired Smart Cable—so the robots can send messages to each other.

<code>MessageLink(smartport, name, linktype, wired)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>smartport</code> | The Smart Port used for this link—the port the V5 Robot Radio is connected to (wireless) or the Smart Cable is plugged into (wired). Written as <code>Ports.PORTx</code> where x is the port number. |
| <code>name</code> | The unique name to give this link as a string.<br>**Note:** This name should be long enough to create a unique ID so it doesn’t accidentally match another team’s link. |
| <code>linktype</code> | The role this Brain will use for this link pair. Each pair must include **one Manager** and **one Worker**:<ul><li><code>VexlinkType.MANAGER</code> – Use for the robot that will send more or larger messages. Managers have higher outbound bandwidth (~1040 bytes/sec).</li><li><code>VexlinkType.WORKER</code> – Use for the robot that will send fewer or smaller messages. Workers have lower outbound bandwidth (~520 bytes/sec).</li></ul> |
| <code>wired</code> | Optional. Whether this link is wired or wireless:<ul><li><code>True</code> – The V5 Brains are connected via a Smart Cable.</li><li><code>False</code> (default) – The V5 Brains connect wirelessly using V5 Robot Radios.</li></ul> |

> __Code for Robot 1__
> ```python
> """
> Create a wireless link in Port 1
> name: VEXRoboticsLink123456789
> linktype: Manager
> """
> link = MessageLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.MANAGER)
> ```
> __Code for Robot 2__
> ```python
> """
> Create a wireless link in Port 1
> name: VEXRoboticsLink123456789
> linktype: Worker
> """
> link = MessageLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.WORKER)
> ```

## Available Methods

Once your MessageLink is set up and the Brains are linked, you can use the methods below to send, receive, and respond to messages.

### is_linked
<code>is_linked</code> method returns whether the V5 Brains on a MessageLink are paired with one another.
- <code>True</code> – The two V5 Brains are paired and communicating on this link.
- <code>False</code> – The two V5 Brains are not paired on this link.

**Note:** It is good practice to always check to ensure the V5 Brains are linked at the start of a project before running any further code.

**Usage:**<br>
<code>link.is_linked()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

> __Code for Robot 1__
> ```python
> # Tell the other robot when the screen is being pressed
> 
> # Create the link
> link = MessageLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.MANAGER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 1 - Manager")
> 
> # Continuously send if the screen is being pressed
> while True:
>     if brain.screen.pressing():
>         link.send("pressed")
>     else:
>         link.send("released")
> 
>     wait(50, MSEC)
> ```
> 
> __Code for Robot 2__
> ```python
> # Display if the other robot's screen is being pressed
>
> # Create the link
> link = MessageLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.WORKER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> # Continuously check if Robot 1 has sent "pressed"
> while True:
>     brain.screen.clear_screen()
>     brain.screen.set_cursor(1, 1)
>     brain.screen.print("Robot 2 - Worker")
>     brain.screen.next_row()
> 
>     if link.receive() == "pressed":
>         brain.screen.new_line()
>         brain.screen.print("Manager is being pressed!")
> 
>     wait(50, MSEC)
> ```


### send
<code>send</code> sends a string and/or an integer and/or float to the other linked V5 Brain.

**Usage:**<br>
<code>send(string, integer, float)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>string</code> | The string to send to the other linked V5 Brain. |
| <code>integer</code> | Optional. An integer to send to the other linked V5 Brain. |
| <code>float</code> | Optional. A float to send to the other linked V5 Brain. Floats are formatted to 4 decimal places; if fewer decimals are provided, trailing zeros are added until 4 are shown. |

If only <code>string</code> is sent, the other linked V5 Brain receives that exact string.

If <code>integer</code> and/or <code>float</code> are included, the receiving Brain gets a single encoded string that combines all fields in this order: <code>.string_integer_float</code>

**Example:** Using <code>link.send("string", 1, 2.55)</code> is received as <code>.string_1_2.5500</code>.

> __Code for Robot 1__
> ```python
> # Tell the other robot when the screen is being pressed
>
> # Create the link
> link = MessageLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.MANAGER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 1 - Manager")
> 
> # Continuously send if the screen is being pressed
> while True:
>     if brain.screen.pressing():
>         link.send("pressed")
>     else:
>         link.send("released")
> 
>     wait(50, MSEC)
> ```
> 
> __Code for Robot 2__
> ```python
> # Display if the other robot's screen is being pressed
>
> # Create the link
> link = MessageLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.WORKER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> # Continuously check if Robot 1 has sent "pressed"
> while True:
>     brain.screen.clear_screen()
>     brain.screen.set_cursor(1, 1)
>     brain.screen.print("Robot 2 - Worker")
>     brain.screen.next_row()
> 
>     if link.receive() == "pressed":
>         brain.screen.new_line()
>         brain.screen.print("Manager is being pressed!")
> 
>     wait(50, MSEC)
> ```

> __Code for Robot 1__
> ```python
> # Tell the other robot where the screen was pressed
>
> # Create the link
> link = MessageLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.MANAGER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 1 - Manager")
> brain.screen.next_row()
> brain.screen.print("Tap to send circles")
> 
> # Send the coordinates whenever the screen is pressed
> while True:
>     if brain.screen.pressing():
>         x = brain.screen.x_position()
>         y = brain.screen.y_position()
> 
>         link.send("touch", x, y)
> 
>     wait(10, MSEC)
> ```
> 
> __Code for Robot 2__
> ```python
> # Draw a circle where Robot 1's screen was pressed
> 
> # Create the link
> link = MessageLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.WORKER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 2 - Worker")
> 
> while True:
>     # Get the full encoded string
>     circle_coordinates = link.receive(200)
> 
>     if circle_coordinates:
> 
>         # Split the encoded string by _
>         parts = circle_coordinates.split("_")
> 
>         if len(parts) == 3:
>             # Convert the coordinates back into numbers
>             x = float(parts[1])
>             y = float(parts[2])
> 
>             brain.screen.set_fill_color(Color.WHITE)
>             brain.screen.draw_circle(x, y, 20)
> 
>     wait(10, MSEC)
> ```

### receive
<code>receive</code> returns the next queued message from the other linked V5 Brain. Messages are read in FIFO order (oldest unread first). If the queue is empty when <code>receive</code> is called, it waits up to the specified <code>timeout</code> for a new message. If no message arrives in that window, <code>receive</code> returns <code>None</code>, and any message sent afterward remains in the queue to be read the next time <code>receive</code> is used.

If the other linked V5 Brain sent only a <code>string</code>, <code>receive</code> returns that exact string.

If the other linked V5 Brain sent an integer and/or float, <code>receive</code> returns a single encoded string that combines all fields in this order: <code>.string_integer_float</code>

For example, if the other linked V5 Brain uses <code>link.send("string", 1, 2.55)</code>, then using <code>link.receive()</code> returns an encoded string such as <code>.string_1_2.5500</code>. You can split this encoded string (see the examples below) to extract the message name, integer, and float values.

If you’d rather avoid manual splitting/parsing, use [<code>received</code>](#received) to register a handler for a specific message name; the handler receives the sent values as arguments.

**Usage:**<br>
<code>receive(timeout)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>timeout</code> | Optional. How long in milliseconds <code>receive</code> will wait for a new message only if the queue is empty. Default is 300,000 (300 seconds). |

> __Code for Robot 1__
> ```python
> # Tell the other robot when the screen is being pressed
> 
> # Create the link
> link = MessageLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.MANAGER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 1 - Manager")
> 
> # Continuously send if the screen is being pressed
> while True:
>     if brain.screen.pressing():
>         link.send("pressed")
>     else:
>         link.send("released")
> 
>     wait(50, MSEC)
> ```
> 
> __Code for Robot 2__
> ```python
> # Display if the other robot's screen is being pressed
> 
> # Create the link
> link = MessageLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.WORKER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> # Continuously check if Robot 1 has sent "pressed"
> while True:
>     brain.screen.clear_screen()
>     brain.screen.set_cursor(1, 1)
>     brain.screen.print("Robot 2 - Worker")
>     brain.screen.next_row()
> 
>     if link.receive() == "pressed":
>         brain.screen.new_line()
>         brain.screen.print("Manager is being pressed!")
> 
>     wait(50, MSEC)
> ```

> __Code for Robot 1__
> ```python
> # Send a math problem for the other Brain to solve
> 
> # Create the link
> link = MessageLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.MANAGER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 1 - Manager")
> 
> """
> Change whether to "add" or "subtract",
> then what numbers to use in the operation.
> """
> link.send("add", 7, 2.5)
> ```
> 
> __Code for Robot 2__
> ```python
> # Solve the math problem that the other Brain sends
> 
> # Create the link
> link = MessageLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.WORKER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 2 - Worker")
> brain.screen.next_row()
> 
> math_problem = link.receive()
> 
> if math_problem:
> 
>     # Split the encoded string by _
>     parts = math_problem.split("_")
> 
>     if len(parts) == 3:
>         # Remove the . from the beginning of the string
>         operator = "".join([c for c in parts[0] if c.isalpha()])
> 
>         # Separate out the numbers for the operation
>         a = int(parts[1])
>         b = float(parts[2])
> 
>         # Use what operator was sent
>         if operator == "add":
>             result = a + b
>         elif operator == "subtract":
>             result = a - b
>         # If neither add or subtract is sent, do nothing
>         else:
>             pass
> 
> brain.screen.print("Result = ", result)
> ```

### received
<code>received</code> registers a function to be called whenever the V5 Brain receives a sent message.

**Usage:**<br>
<code>link.received(message, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>message</code> | The message name (string) to match. When a received message’s name matches this value, the <code>callback</code> function is called. |
| <code>callback</code> | A previously defined [function](/home/python/Logic/Functions.md) that runs when the V5 Brain **receives** a message matching <code>message</code>. |

<code>received</code> callbacks are called with four arguments:

**Callback Signature:**<br>
<code>callback(message, linkname, index, value)</code>

| Argument | Description |
|:--:|---|
| <code>message</code> | The message name that was received (for example, <code>"add"</code>). |
| <code>linkname</code> | The link name the message was received from. |
| <code>index</code> | The integer value sent with the message (if provided). |
| <code>value</code> | The float value sent with the message (if provided). |


> __Code for Robot 1__
> ```python
> # Send a math problem for the other Brain to solve
>
> # Create the link
> link = MessageLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.MANAGER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 1 - Manager")
> 
> """
> Change whether to "add" or "subtract",
> then what numbers to use in the operation.
> """
> link.send("add", 7, 2.5)
> ```
> 
> __Code for Robot 2__
> ```python
> # Solve the math problem that the other Brain sends
> 
> # Create the link
> link = MessageLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.WORKER)
> 
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 2 - Worker")
> brain.screen.next_row()
> 
> # add if "add" is received
> def add_cmd(message, linkname, a, b):
>     result = a + b
>     brain.screen.print("Result = ", result)
> 
> # subtract if ""subtract" is received
> def subtract_cmd(message, linkname, a, b):
>     result = a - b
>     brain.screen.print("Result = ", result)
> 
> # Create event handlers for "add" and "subtract"
> link.received("add", add_cmd)
> link.received("subtract", subtract_cmd)
> ```