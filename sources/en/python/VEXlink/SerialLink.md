---
title: SerialLink | VEX V5 - Python API
description: Explore the Python API reference for using SerialLink with VEX V5. Find detailed descriptions for its methods, parameters, and usages.
---

```{highlight} python
:linenothreshold: 5
```

# SerialLink

```{contents}
:local: true
```

## Introduction

SerialLink lets two V5 Brains communicate by sending and receiving raw serial data over VEX Link. Instead of labeled messages, SerialLink transmits a buffer (a string or a bytearray). This makes it useful for advanced robot-to-robot communication, such as streaming sensor data, sending custom packet formats, or building your own protocol on top of bytes.

Every usage of [<code>send</code>](#send) adds data to the linked V5 Brain’s receive buffer. Data is read in the order it arrives (first-in, first-out). If multiple buffers are sent before the other V5 Brain uses [<code>receive</code>](#receive), they remain queued and are returned one at a time in the order they were sent. Because data can queue, repeatedly sending large buffers every loop may create backlog; for time-critical links, send only what you need.

**Important:** Both robots must be running projects that use <code>SerialLink</code> at the same time, or no data will be sent/received.

This page uses <code>link</code> as the example <code>SerialLink</code> name. Replace it with your own configured name as needed.

Below is a list of available methods:
+ [<code>is_linked</code>](#is-linked) – Returns whether this Brain is actively connected to its paired Brain.
+ [<code>send</code>](#send) – Sends a short message (with optional int/float data) to the paired Brain.
+ [<code>receive</code>](#receive) – Waits for and returns the next incoming message.
+ [<code>received</code>](#received) – Registers a function to be called whenever a new message is received.

## Create a Link

Create a SerialLink on both V5 Brains to establish a communication channel between them—either wirelessly with V5 Robot Radios or through a wired Smart Cable—so the robots can send raw serial data to each other.

<code>SerialLink(smartport, name, linktype, wired)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>smartport</code> | The Smart Port used for this link—the port the V5 Robot Radio is connected to (wireless) or the Smart Cable is plugged into (wired). Written as <code>Ports.PORTx</code> where x is the port number. |
| <code>name</code> | The unique name to give this link as a string.<br>**Note:** This name should be long enough to create a unique ID so it doesn’t accidentally match another team’s link. |
| <code>linktype</code> | The role this Brain will use for this link pair. Each pair must include **one Manager** and **one Worker**:<ul><li><code>VexlinkType.MANAGER</code> – Use for the robot that will send more or larger messages. Managers have higher outbound bandwidth (~1040 bytes/sec).</li><li><code>VexlinkType.WORKER</code> – Use for the robot that will send fewer or smaller messages. Workers have lower outbound bandwidth (~520 bytes/sec).</li></ul> |
| <code>wired</code> | Optional. Whether this link is wired or wireless:<ul><li><code>True</code> – The V5 Brains are connected via a Smart Cable.</li><li><code>False</code> (default) – The V5 Brains connect wirelessly using V5 RObot Radios.</li></ul> |

> __Code for Robot 1__
> ```python
> """
> Create a wireless link in Port 1
> name: VEXRoboticsLink123456789
> linktype: Manager
> """
> link = SerialLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.MANAGER)
> ```
> __Code for Robot 2__
> ```python
> """
> Create a wireless link in Port 1
> name: VEXRoboticsLink123456789
> linktype: Worker
> """
> link = SerialLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.WORKER)
> ```

## Available Methods

Once your SerialLink is set up and the Brains are linked, you can use the methods below to send, receive, and respond to raw serial data.

### is_linked
<code>is_linked</code> method returns whether the V5 Brains on a SerialLink are paired with one another.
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
> # Send a message to the other robot
>
> # Create the link
> link = SerialLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.MANAGER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 1 - Manager")
> 
> link.send("HELLO")
> ```
> 
> __Code for Robot 2__
> ```python
> # Display the message that Robot 1 sends
>
> # Create the link
> link = SerialLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.WORKER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 2 - Worker")
> brain.screen.next_row()
> 
> def received_message(bytearray, length):
>     # Slice the bytearray to the valid data
>     data = bytearray[:length]  
>     # Decode and strip the message before displaying it
>     text = data.decode().strip()
>     brain.screen.print("Got: ", text)
> 
> # Call received_message whenever a message is received
> link.received(received_message)
> ```

### send
<code>send</code> transmits raw serial bytes to the other linked V5 Brain.

When reading that data with [<code>receive</code>](#receive), <code>receive</code> will only return once it has collected the number of bytes specified by its <code>length</code> parameter. Because of that, if your code always calls <code>receive</code> with a fixed <code>length</code>, you should ensure each message sent with <code>send</code> is exactly that many bytes (often by padding) so the receiver doesn’t block waiting for additional bytes.

If you don’t want to depend on an exact byte count, use [<code>received</code>](#received) instead; it lets you handle whatever bytes are available without requiring a specific length.

**Usage:**<br>
<code>send(buffer)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>buffer</code> | The data to send to the other linked V5 Brain. This can be a <code>string</code> or a <code>bytearray</code>. |

> __Code for Robot 1__
> ```python
> # Send a message to the other robot
>
> # Create the link
> link = SerialLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.MANAGER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 1 - Manager")
> 
> link.send("HELLO")
> ```
> 
> __Code for Robot 2__
> ```python
> # Display the message that Robot 1 sends
>
> # Create the link
> link = SerialLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.WORKER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 2 - Worker")
> brain.screen.next_row()
> 
> def received_message(bytearray, length):
>     # Slice the bytearray to the valid data
>     data = bytearray[:length]  
>     # Decode and strip the message before displaying it
>     text = data.decode().strip()
>     brain.screen.print("Got: ", text)
> 
> # Call received_message whenever a message is received
> link.received(received_message)
> ```


### receive
<code>receive</code> returns serial data from the other linked V5 Brain in FIFO order (oldest unread data first).

Because <code>receive</code> waits for an exact byte count, fixed-length messaging often requires padding when using <code>send</code> so each message reaches the expected size. If the sender transmits fewer than <code>length</code> bytes, <code>receive</code> will continue waiting for the remaining bytes and not return anything.

If the queue is empty and you provide a <code>timeout</code>, <code>receive</code> waits up to that many milliseconds for new data. If nothing arrives in that window, it returns <code>None</code>. Any data sent afterward remains queued to be read later.


**Usage:**<br>
<code>receive(length, timeout)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>length</code> | The number of bytes to receive. <code>receive</code> waits until this many bytes have arrived, then returns them as a <code>bytearray</code>. If <code>length</code> is <code>0</code>, <code>receive</code> returns <code>None</code> immediately. If you request more bytes than the sender transmits, <code>receive</code> will keep waiting. If the sender transmits more than this, the returned buffer is limited to <code>length</code> bytes. |
| <code>timeout</code> | Optional. How long in milliseconds <code>receive</code> will wait for a new message only if the queue is empty. Default is 300000 (300 seconds). |

> __Code for Robot 1__
> ```python
> # Send a math problem for the other Brain to solve
>
> # Create the link
> link = SerialLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.MANAGER)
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
> packet = "add,7,2.5"
> 
> # Pad with spaces until it's exactly 16 bytes
> while len(packet) < 16:
>     packet = packet + " "
> 
> link.send(packet)
> ```
> 
> __Code for Robot 2__
> ```python
> # Solve the math problem that the other Brain sends
>
> # Create the link
> link = SerialLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.WORKER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 2 - Worker")
> brain.screen.next_row()
> 
> # Receive exactly 16 bytes
> buffer = link.receive(16)
> 
> # Remove the added " " padding
> text = buffer.decode().strip()
> 
> # Separate the operator and numbers
> parts = text.split(",")
> 
> operator = parts[0]
> a = float(parts[1])
> b = float(parts[2])
> 
> # Use what operator was sent
> if operator == "add":
>     result = a + b
> elif operator == "subtract":
>     result = a - b
> # If not "add" or "subtract", do nothing
> else:
>     pass
> 
> brain.screen.print("Result = ", result)
> ```


### received
<code>received</code> registers a function to be called whenever the V5 Brain receives serial data.

**Usage:**<br>
<code>link.received(callback)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](/home/python/Logic/Functions.md) that executes when the V5 Brain receives serial data. | 

<code>received</code> callbacks are called with two arguments:

**Callback Signature:**<br>
<code>callback(buffer, length)</code>

| Argument | Description |
|:--:|---|
| <code>buffer</code> | A <code>bytearray</code> containing the received serial data. The bytearray may be larger than the received message. |
| <code>length</code> | The number of valid bytes received in <code>buffer</code> for this callback. Use <code>buffer[:length]</code> to access the received data. |

> __Code for Robot 1__
> ```python
> # Send a message to the other robot
>
> # Create the link
> link = SerialLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.MANAGER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 1 - Manager")
> 
> link.send("HELLO")
> ```
> 
> __Code for Robot 2__
> ```python
> # Display the message that Robot 1 sends
>
> # Create the link
> link = SerialLink(Ports.PORT1, "VEXRoboticsLink123456789", VexlinkType.WORKER)
> 
> # Do not run code UNTIL the Brains are linked
> while not link.is_linked():
>     wait(0.1, SECONDS)
> 
> brain.screen.print("Robot 2 - Worker")
> brain.screen.next_row()
> 
> def received_message(bytearray, length):
>     # Slice the bytearray to the valid data
>     data = bytearray[:length]  
>     # Decode and strip the message before displaying it
>     text = data.decode().strip()
>     brain.screen.print("Got: ", text)
> 
> # Call received_message whenever a message is received
> link.received(received_message)
> ```