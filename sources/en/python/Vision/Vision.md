---
title: Vision Sensor | VEX V5 - Python API
description: Explore the Python API reference for the Vision Sensor with VEX V5. Find detailed descriptions for methods, parameters, and usage examples.
---

```{highlight} python
:linenothreshold: 5
```

# Vision

```{contents}
:local: true
```

## Introduction

The Vision Sensor for VEX V5 detects and tracks Color Signatures and Color Codes. This allows the Vision Sensor to analyze its surroundings and react based on detected visual data.

This page uses <code>vision_1</code>, <code>RED_BOX</code>, and <code>BOX_CODE</code> as the example Vision Sensor, Color Signature, and Color Code names respectively. Replace them with your own configured names as needed.

Below is a list of all methods:

**Getters – Get data from the Vision Sensor.**
- [<code>take_snapshot</code>](#take-snapshot) – Captures data for a specific Color Signature or Color Code.
- [<code>largest_object</code>](#largest-object) – Select the largest object from the snapshot.
- [<code>installed</code>](#installed) – Whether the Vision Sensor is connected to the V5 Brain.

**Properties – Object data returned from [<code>take_snapshot</code>](#take_snapshot).**  
- [<code>.exists</code>](#exists) – Whether the object exists in the current detection as a Boolean.
- [<code>.width</code>](#width) – Width of the detected object in pixels.
- [<code>.height</code>](#height) – Height of the detected object in pixels.
- [<code>.centerX</code>](#centerx) – X position of the object’s center in pixels.
- [<code>.centerY</code>](#centery) – Y position of the object’s center in pixels.
- [<code>.angle</code>](#angle) – Orientation of the Color Code in degrees.
- [<code>.originX</code>](#originx) – X position of the object’s top-left corner in pixels.  
- [<code>.originY</code>](#originy) – Y position of the object’s top-left corner in pixels.  

**Constructors – Manually initialize and configure the Vision Sensor and its signatures.**
- [<code>Vision</code>](#vision) – Creates a Vision Sensor.
- [<code>Signature</code>](#signature) – Creates a Color Signature.
- [<code>Code</code>](#code) – Creates a Color Code.

<!-- In VEXcode, the initialization of the Vision Sensor and its configured [Color Signatures](#color-signatures) and [Color Codes](#color-code) is done automatically. For the examples below, the configured Vision Sensor will be named <code>vision_1</code>. To manually initialize and construct a Vision Sensor and its Color Signatures and Color Codes, refer to the [Constructors](#constructors) section on this page. -->

## Getters

### take_snapshot

```{vexcode_new}
id: v5_sensing_vision_take_snapshot
```

<code>take_snapshot</code> filters data from the Vision Sensor frame to a single signature — a saved description of something the sensor can recognize, such as a configured Color Signature or Color Code — and returns a tuple.

[Color Signatures](#color-signatures) and [Color Codes](#color-codes) must be configured first in the Vision Utility before they can be used with this method.

The tuple stores objects ordered from largest to smallest by width, starting at index 0. Each object's [properties](#properties) can be accessed using its index. An empty tuple is returned if no matching objects are detected.

**Usage:**<br>
<code>vision_1.take_snapshot(SIGNATURE)</code>

| Parameters | Description |
|:----------:|-------------|
| <code>SIGNATURE</code> | Filters the dataset to only include data of the given signature. Available signatures are:<br><ul><li>Color Signatures or Color Codes - The name of the Vision Sensor, two underscores, and then the Color Signature's or Color Code's name. For example: <code>vision_1__RED_BOX</code>.</li></ul> |

```python
# Move forward if a red object is detected
while True:
    red_box = vision_1.take_snapshot(vision_1__RED_BOX)
    if red_box[0].exists:
        drivetrain.drive_for(FORWARD, 10, MM)
    wait(5, MSEC)
```

#### Color Signatures
A color signature is a unique color that the Vision Sensor can recognize. These signatures allow the sensor to detect and track objects based on their color. Once a Color Signature is configured, the sensor can identify objects with that specific color in its field of view. Color signatures are used with [<code>take_snapshot</code>](#take_snapshot) to process and detect colored objects in real-time.

In order to use a configured Color Signature in a project, its name must be the name of the Vision Sensor, two underscores, and then the Color Signature's name. For example: <code>vision_1__RED_BOX</code>.

```python
# Display if any objects match the RED_BOX signature
while True:
    brain.screen.set_cursor(1, 1)
    brain.screen.clear_row(1)
    # Change to any configured Color Signature
    red_box = vision_1.take_snapshot(vision_1__RED_BOX)
    if red_box[0].exists:
        brain.screen.print("Color signature detected!")
        wait(100, MSEC)
```

#### Color Codes
A color code is a structured pattern made up of color signatures arranged in a specific order. These codes allow the Vision Sensor to recognize predefined patterns of colors. Color codes are useful for identifying complex objects or creating unique markers for autonomous navigation.

In order to use a configured Color Code in a project, its name must be the name of the Vision Sensor, two underscores, and then the Color Code's name. For example: <code>vision_1__BOX_CODE</code>.

```python
# Display if any objects match the BOX_CODE code
while True:
    brain.screen.set_cursor(1, 1)
    brain.screen.clear_row(1)
    # Change to any configured Color Code
    box_code = vision_1.take_snapshot(vision_1__BOX_CODE)
    if box_code[0].exists:
        brain.screen.print("Color code detected!")
        wait(100, MSEC)
```

### largest_object

```{vexcode_new}
id: exp_vision_vision_largest_object
```

<code>largest_object</code> retrieves the largest detected object to get data from in the tuple returned from the latest use of [<code>take_snapshot</code>](#take_snapshot).

This method can be used to always get the largest object from a tuple without specifying an index.

**Usage:**<br>
<code>vision_1.largest_object()</code>

```python
# Turn slowly until the largest object is centered in
# front of the Vision Sensor
drivetrain.set_turn_velocity(10, PERCENT)
drivetrain.turn(RIGHT)

while True:
    red_box = vision_1.take_snapshot(vision_1__RED_BOX)

    if red_box[0].exists:
        if 140 < vision_1.largest_object().centerX < 180: 
            drivetrain.stop()

    wait(10,MSEC)
```

### installed

<code>installed</code> returns a Boolean indicating whether the Vision Sensor is currently connected to the V5 Brain.
- <code>True</code> – The Vision Sensor is connected to the V5 Brain.
- <code>False</code> – The Vision Sensor is not connected to the V5 Brain.

**Usage:**<br>
<code>vision_1.installed()</code>

| Parameters       | Description                                                                 |
|:------------------: | :-----------------------------------------------------------------------------|
|  | This method has no parameters. |

```python
# Display a message if the Vision Sensor is connected
if vision_1.installed():
    brain.screen.print("Vision Sensor Installed!")
```


## Properties

There are eight properties that are included with each object stored in a tuple after [<code>take_snapshot</code>](#take_snapshot) is used.

All property values describe the detected object's position and size in the Vision Sensor's view at the moment <code>take_snapshot</code> was used. These values are measured in pixels, based on the sensor's 316 by 212 pixel resolution.

### .exists

```{vexcode_new}
id: v5_vision_object_exists
```

<code>.exists</code> returns a Boolean indicating if the index exists in the tuple or not.
- <code>True</code>: The index exists.
- <code>False</code>: The index does not exist.

```python
# Check if at least one red object is detected
# You will receive an error if no objects are detected

while True:
    brain.screen.clear_screen()
    brain.screen.set_cursor(1, 1)
    red_objects = vision_1.take_snapshot(vision_1__RED_BOX)

    if red_objects[0].exists:
        brain.screen.print("At least 1")
            
    else:
        brain.screen.print("No red objects")

    wait(0.5, SECONDS)
```

### .width

```{vexcode_new}
id: v5_vision_object_width
```

<code>.width</code> returns the width of the detected object in pixels, which is an integer between 1 and 316.

```python
# Move towards a blue object until its width is
# larger than 100 pixels
while True:
    blue_box = vision_1.take_snapshot(vision_1__BLUE_BOX)

    if blue_box[0].exists:
        if blue_box[0].width < 100:
            drivetrain.drive_for(FORWARD, 10, MM)
    else:
        drivetrain.stop()

    wait(50, MSEC)
```

### .height

```{vexcode_new}
id: v5_vision_object_height
```

<code>.height</code> returns the height of the detected object in pixels, which is an integer between 1 and 212.

```python
# Move towards a blue object until its height is
# larger than 100 pixels
while True:
    blue_box = vision_1.take_snapshot(vision_1__BLUE_BOX)

    if blue_box[0].exists:
        if blue_box[0].height < 100:
            drivetrain.drive_for(FORWARD, 10, MM)
    else:
        drivetrain.stop()

    wait(50, MSEC)
```

### .centerX

```{vexcode_new}
id: v5_vision_object_centerX
```

<code>.centerX</code> returns the x-coordinate of the detected object’s center in pixels, which is an integer between 0 and 316.

```python
# Turn slowly until the largest blue object is centered
# in front of the Vision Sensor.
drivetrain.set_turn_velocity(10, PERCENT)
drivetrain.turn(RIGHT)

while True:
    blue_box = vision_1.take_snapshot(vision_1__BLUE_BOX)

    if blue_box[0].exists:
        if 140 < vision_1.largest_object().centerX < 180: 
            drivetrain.stop()

    wait(10,MSEC)
```

### .centerY

```{vexcode_new}
id: v5_vision_object_centerY
```

<code>.centerY</code> returns the y-coordinate of the detected object’s center in pixels, which is an integer between 0 and 212.

```python
# Move towards a blue object until its
# center y-coordinate is more than 140 pixels
while True:
    blue_box = vision_1.take_snapshot(vision_1__BLUE_BOX)

    if blue_box[0].exists:
        if blue_box[0].centerY < 140:
            drivetrain.drive(FORWARD)
    else:
        drivetrain.stop()

    wait(50, MSEC)
```

### .angle

```{vexcode_new}
id: v5_vision_object_angle
```

<code>.angle</code> returns the orientation of the detected object in degrees, which is an integer between 0 and 359.

```python
# Turn left or right depending on how a
# configured box code is rotated
while True: 
    box_code = vision_1.take_snapshot(vision_1__BOX_CODE)

    if box_code[0].exists: 
        if 70 < box_code[0].angle < 110:
            drivetrain.turn_for(RIGHT, 45, DEGREES)
            
        elif 250 < box_code[0].angle < 290:
            drivetrain.turn_for(LEFT, 45, DEGREES)
        
        else:
            drivetrain.stop()

    wait(50, MSEC)
```

### .originX

```{vexcode_new}
id: v5_vision_object_originX
```

<code>.originX</code> returns the x-coordinate of the top-left corner of the detected object’s bounding box in pixels, which is an integer between 0 and 316.

```python
# Display if a red object is to the
# left or the right
while True:
    brain.screen.clear_screen()
    brain.screen.set_cursor(1,1)
    
    red_box = vision_1.take_snapshot(vision_1__RED_BOX)
    
    if red_box[0].exists:
        if red_box[0].originX < 160:
            brain.screen.print("To the left!")
        else: 
            brain.screen.print("To the right!")

    wait(50, MSEC)
```

### .originY

```{vexcode_new}
id: v5_vision_object_originY
```

<code>.originY</code> returns the y-coordinate of the top-left corner of the detected object’s bounding box in pixels, which is an integer between 0 and 212.

```python
# Display if a red object is close or far
# from the robot
while True:
    brain.screen.clear_screen()
    brain.screen.set_cursor(1,1)
    
    red_box = vision_1.take_snapshot(vision_1__RED_BOX)

    if red_box[0].exists:
        if red_box[0].originY < 80:
            brain.screen.print("Far")
        else: 
            brain.screen.print("Close")

    wait(50, MSEC)
```

## Constructors

Constructors are used to manually create <code>Vision</code>, <code>Signature</code>, and <code>Code</code> objects, which are necessary for configuring the Vision Sensor outside of VEXcode.

### Vision

<code>Vision</code> creates a Vision Sensor.

**Usage**

<code>Vision(smartport, brightness, sigs)</code>

| Parameters | Description |
|:---------:|:------------|
| <code>smartport</code>    | The Smart Port that the Vision Sensor is connected to, written as <code>Ports.PORTx</code> where x is the number of the port.  |
| <code>brightness</code>    | Optional. The brightness value for the Vision Sensor, from 1 to 100.   |
| <code>sigs</code>    | Optional. The name of one or more [Color Signature](#signature) or [Color Code](#code) objects separated by commas (<code>,</code>).  |

```python
# Create the Color Signatures
RED_BOX = Signature(1, 10121, 10757, 10439,-1657, -1223, -1440, 2.5, 1)
BLUE_BOX = Signature(2, -4443, -3373, -3908,6253, 7741, 6997, 2.5, 1)

# Create the Color Code
BOX_CODE = Code(RED_BOX, BLUE_BOX)

"""
Create a Vision Sensor with the following values:
- Port 1
- brightness: 80
- RED_BOX and BOX_CODE signatures
"""
vision_1 = Vision(Ports.PORT1, 80, RED_BOX, BOX_CODE)
```

### Signature

<code>Signature</code> creates a Color Signature. Up to seven different Color Signatures can be stored on a Vision Sensor at once.

**Usage:**

<code>Signature(index, uMin, uMax, uMean, vMin, vMax, vMean, rgb, type)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>index</code>   | The <code>Signature</code> object's index, from 1 - 7. **Note:** Creating two <code>Signature</code> objects with the same index number will cause the second created object to override the first. |
| <code>uMin</code>     | The value from <code>uMin</code> in the Vision Utility. |
| <code>uMax</code>   | The value from <code>uMax</code> in the Vision Utility. |
| <code>uMean</code>    | The value from <code>uMean</code> in the Vision Utility. |
| <code>vMin</code>  | The value from <code>vMin</code> in the Vision Utility.  |
| <code>vMax</code>  | The value from <code>vMax</code> in the Vision Utility.  |
| <code>vMean</code>  | The value from <code>vMean</code> in the Vision Utility.  |
| <code>rgb</code>  | The value from <code>rgb</code> in the Vision Utility.  |
| <code>type</code>  | The value from <code>type</code> in the Vision Utility. |

In order to obtain the values to create a Color Signature, go to the [Vision Utility](https://vision.vexcode.cloud/). Once a Color Signature is configured, copy the parameter values from the Configuration window.

```python
"""
Create a Color Signature with the following values:
- index: 1
- uMin: 10121
- uMax: 10757
- uMean: 10439
- vMin: -1657
- vMax: -1223
- vMean: -1440
- rgb: 2.5
- type: 1
"""
RED_BOX = Signature(1, 10121, 10757, 10439,-1657, -1223, -1440,2.5, 1)
```

### Code

<code>Code</code> creates a Color Code. It requires at least two already defined Color Signatures in order to be used. Up to eight different Color Codes can be stored on a Vision Sensor at once.

**Usage:**

<code>Code(sig1, sig2, sig3, sig4, sig5)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>sig1</code>   | A previously created [Color Signature](#signature). |
| <code>sig2</code>     | A previously created [Color Signature](#signature). |
| <code>sig3</code>   | Optional. A previously created [Color Signature](#signature). |
| <code>sig4</code>    | Optional. A previously created [Color Signature](#signature). |
| <code>sig5</code>  | Optional. A previously created [Color Signature](#signature).  |

```python
# Create the Color Signatures
RED_BOX = Signature(1, 10121, 10757, 10439,-1657, -1223, -1440, 2.5, 1)
BLUE_BOX = Signature(2, -4443, -3373, -3908,6253, 7741, 6997, 2.5, 1)

# Create a Color Code with the Color Signatures
BOX_CODE = Code(RED_BOX, BLUE_BOX)
```
