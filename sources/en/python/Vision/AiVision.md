---
title: AI Vision Sensor | VEX V5 - Python API
description: Explore the Python API reference for the AI Vision Sensor for V5. Find detailed descriptions for methods, parameters, and usage examples.
---

```{highlight} cpp
:linenothreshold: 5
```

# AI Vision

```{contents}
:local: true
```

## Introduction

The AI Vision Sensor can detect and track objects, colors, and AprilTag IDs. This allows the robot to analyze its surroundings, follow objects, and react based on detected visual data.

This page uses <code>ai_vision_1</code>, <code>RED_BOX</code>, and <code>BOX_CODE</code> as the example AI Vision Sensor, Color Signature, and Color Code names respectively. Replace them with your own configured names as needed.

Below is a list of all methods:

**Getters – Get data from the AI Vision Sensor.**
- [<code>take_snapshot</code>](#take-snapshot) – Captures data for a specific signature.
- [<code>installed</code>](#installed) – Whether the AI Vision Sensor is connected to the V5 Brain.

**Properties – Object data returned from [<code>take_snapshot</code>](#take-snapshot).**
- [<code>.exists</code>](#exists) – Whether the object exists in the current detection.
- [<code>.width</code>](#width) – Width of the detected object.
- [<code>.height</code>](#height) – Height of the detected object.
- [<code>.centerX</code>](#centerx) – X position of the object’s center.
- [<code>.centerY</code>](#centery) – Y position of the object’s center.
- [<code>.angle</code>](#angle) – Orientation of the Color Code.
- [<code>.originX</code>](#originx) – X position of the object’s top-left corner.
- [<code>.originY</code>](#originy) – Y position of the object’s top-left corner.
- [<code>.id</code>](#id) – Classification or tag ID of the object.
- [<code>.score</code>](#score) – Confidence score for AI Classifications.

**Constructors – Manually initialize and configure the AI Vision Sensor and its signatures.**
- [<code>AiVision</code>](#aivision) – Creates an AI Vision Sensor.
- [<code>Colordesc</code>](#colordesc) – Creates a Color Signature.
- [<code>Codedesc</code>](#codedesc) – Creates a Color Code.
- [<code>Tagdesc</code>](#tagdesc) – Creates an AprilTag ID.

## Getters

### take_snapshot

```{vexcode}
id: v5_vision_aivision_snapshot
```

```{vexcode_new}
id: v5_sensing_aivision_take_snapshot
```

<code>take_snapshot</code> filters data from the AI Vision Sensor's frame to a single signature — a saved description of something the sensor can recognize, such as a pre-trained object, an AprilTag ID, or a configured Color Signature or Color Code — and returns a [tuple](../Logic/Variables.md#tuple).

[Color Signatures](#color-signatures) and [Color Codes](#color-codes) must be configured first in the Vision Utility before they can be used with this method.

The tuple stores objects ordered from largest to smallest by width, starting at index 0. Each object's [properties](#properties) can be accessed using its index. An empty tuple is returned if no matching objects are detected.

**Usage:**<br>
<code>ai_vision_1.take_snapshot(SIGNATURE)</code>

| Parameters | Description |
|:----------:|-------------|
| <code>SIGNATURE</code> | Filters the dataset to only include data of the given signature. Available signatures are:<br><ul><li>Color Signatures or Color Codes - The name of the AI Vision Sensor, two underscores, and then the Color Signature's or Color Code's name. For example: <code>ai_vision_1__RED_BOX</code>.</li><li><code>AiVision.ALL_AIOBJS</code> - Cubes, rings, and balls.</li><li><code>AiVision.ALL_TAGS</code> - All AprilTag IDs.</li></ul> |
| <code>count</code> | Optional. Sets the maximum number of objects that can be returned from 1 to 24. The default is 8. |

```python
# Drive forward if an object is detected
while True:
    objects = ai_vision_1.take_snapshot(AiVision.ALL_AIOBJS)
    if objects[0].exists:
        drivetrain.drive_for(FORWARD, 50, MM)
    wait(50, MSEC)
```

**Note:** The returned tuple can be sorted by any [property](#properties), not just width, using Python's <code>sorted</code> function. For example, sorting by AprilTag ID:

```python
# Print each detected AprilTag ID in ascending order by ID
while True:
    apriltags = sorted(ai_vision_1.take_snapshot(AiVision.ALL_TAGS), key=id)
    for tag in apriltags:
        print(tag.id)
    wait(1, SECONDS)
```

Or sorting by height instead:

```python
# Print each detected AprilTag ID in ascending order by height
while True:
    apriltags_by_height = sorted(ai_vision_1.take_snapshot(AiVision.ALL_TAGS), key=lambda tag: tag.height)
    for tag in apriltags_by_height:
        print(tag.height)
    wait(1, SECONDS)
```

#### AI Classifications

The AI Vision Sensor can detect different objects under certain AI Classifications. Depending on the AI Classification model selected when configuring the AI Vision Sensor in the Devices window, different objects will be detected. The currently available models are:

**Classroom Elements**

| ID Number | AI Classification |
|:--:|--|
| 0 | <code>BLUE_BALL</code>    |
| 1 | <code>GREEN_BALL</code>   |
| 2 | <code>RED_BALL</code>     |
| 3 | <code>BLUE_RING</code>    |
| 4 | <code>GREEN_RING</code>   |
| 5 | <code>RED_RING</code>     |
| 6 | <code>BLUE_CUBE</code>    |
| 7 | <code>GREEN_CUBE</code>   |
| 8 | <code>RED_CUBE</code>     |

**VEX V5 Robotics Competition High Stakes**

| ID Number | AI Classification |
|:------------------:|--|
| 0 | <code>MOBILE_GOAL</code>    |
| 1 | <code>RED_RING</code>   |
| 2 | <code>BLUE_RING</code>     |

**VEX V5 Robotics Competition Push Back**

| ID Number | AI Classification |
|:------------------:|--|
| 0 | <code>BLUE_BLOCK</code>    |
| 1 | <code>RED_BLOCK</code>   |

**VEX V5 Robotics Competition Override**

| ID Number | AI Classification |
|:------------------:|--|
| 0 | <code>RED_BLUE_PIN</code>    |
| 1 | <code>BLUE_YELLOW_PIN</code>   |
| 2 | <code>RED_YELLOW_PIN</code>     |
| 3 | <code>YELLOW_PIN</code>    |
| 4 | <code>CUP</code>   |

#### Color Signatures
A Color Signature is a unique color that the AI Vision Sensor can recognize. These signatures allow the AI Vision Sensor to detect and track objects based on their color. Once a Color Signature is configured, the sensor can identify objects with that specific color in its field of view. Color signatures are used with [<code>take_snapshot</code>](#take-snapshot) to process and detect colored objects in real-time.

In order to use a configured Color Signature in a project, its name must be the name of the sensor, two underscores, and then the Color Signature's name. For example: <code>ai_vision_1__RED_BOX</code>.

```python
# Display if any objects match the RED_BOX signature
while True:
    brain.screen.set_cursor(1, 1)
    brain.screen.clear_row(1)
    # Change to any configured Color Signature
    red_box = ai_vision_1.take_snapshot(ai_vision_1__RED_BOX)
    if red_box[0].exists:
        brain.screen.print("Color detected!")
        wait(100, MSEC)
```

#### Color Codes
A Color Code is a structured pattern made up of color signatures arranged in a specific order. These codes allow the AI Vision Sensor to recognize predefined patterns of colors. Color Codes are useful for identifying complex objects or creating unique markers for autonomous navigation.

In order to use a configured Color Code in a project, its name must be the name of the sensor, two underscores, and then the Color Code's name. For example: <code>ai_vision_1__BOX_CODE</code>.

```python
# Display if any objects match the BOX_CODE code
while True:
    brain.screen.set_cursor(1, 1)
    brain.screen.clear_row(1)
    # Change to any configured Color Code
    box_code = ai_vision_1.take_snapshot(ai_vision_1__BOX_CODE)
    if box_code[0].exists:
        brain.screen.print("Code detected!")
        wait(100, MSEC)
```

### installed
<code>installed</code> returns a Boolean indicating whether the AI Vision Sensor is currently connected to the V5 Brain.
- <code>True</code> – The AI Vision Sensor is connected to the V5 Brain.
- <code>False</code> – The AI Vision Sensor is not connected to the V5 Brain.

**Usage:**<br>
<code>ai_vision_1.installed()</code>

| Parameters       | Description                                                                 |
|:------------------: | :-----------------------------------------------------------------------------|
|  | This method has no parameters. |

```python
# Display a message if the AI Vision Sensor is connected
if ai_vision_1.installed():
    brain.screen.print("Installed!")
```

##  Properties

There are ten properties that are included with each object stored in a [tuple](../Logic/Variables.md#tuple) after [<code>take_snapshot</code>](#take-snapshot) is used.

All property values except <code>.id</code> and <code>.score</code> describe the detected object's position and size in the AI Vision Sensor's view at the moment <code>take_snapshot</code> was used. These values are measured in pixels, based on the sensor's 320 by 240 pixel resolution.

### .exists

```{vexcode}
id: v5_ai_vision_object_exists
```

```{vexcode_new}
id: v5_sensing_ai_vision_exists
```

<code>.exists</code> returns a Boolean indicating if the index exists in the tuple or not.
- <code>True</code> – The index exists.
- <code>False</code> – The index does not exist.

```python
# Check if at least two objects are detected
while True:
    brain.screen.clear_screen()
    brain.screen.set_cursor(1, 1)
    objects = ai_vision_1.take_snapshot(AiVision.ALL_AIOBJS)

    if objects[0].exists:
        if objects[1].exists:
            brain.screen.print("At least 2")

        else:
            brain.screen.print("Less than 2")
    wait(50, MSEC)
```

### .width

```{vexcode}
id: v5_ai_vision_vision_object_width
```

```{vexcode_new}
id: v5_sensing_ai_vision_width
```

<code>.width</code> returns the width of the detected object in pixels, which is an integer between 1 and 320.

```python
# Approach an object until it's at least 100 pixels wide
while True:
    objects = ai_vision_1.take_snapshot(AiVision.ALL_AIOBJS)

    if objects[0].exists:
        if objects[0].width < 100:
            drivetrain.drive(FORWARD)
    else:
        drivetrain.stop()
    wait(50, MSEC)
```

### .height

```{vexcode}
id: v5_ai_vision_vision_object_height
```

```{vexcode_new}
id: v5_sensing_ai_vision_height
```

<code>.height</code> returns the height of the detected object in pixels, which is an integer between 1 and 240.

```python
# Approach an object until it's at least 90 pixels tall
while True:
    objects = ai_vision_1.take_snapshot(AiVision.ALL_AIOBJS)

    if objects[0].exists:
        if objects[0].height < 90:
            drivetrain.drive(FORWARD)
    else:
        drivetrain.stop()
    wait(50, MSEC)
```

### .centerX

```{vexcode}
id: v5_ai_vision_vision_object_center_x
```

```{vexcode_new}
id: v5_sensing_ai_vision_centerX
```

<code>.centerX</code> returns the x-coordinate of the detected object’s center in pixels, which is an integer between 0 and 320.

```python
# Turn until an object is directly in front of the sensor
drivetrain.set_turn_velocity(10, PERCENT)
drivetrain.turn(RIGHT)

while True:
    objects = ai_vision_1.take_snapshot(AiVision.ALL_AIOBJS)

    if objects[0].exists:
        if 140 < objects[0].centerX < 180:
            drivetrain.stop()
    wait(10,MSEC)
```

### .centerY

```{vexcode}
id: v5_ai_vision_vision_object_center_y
```

```{vexcode_new}
id: v5_sensing_ai_vision_centerY
```

<code>.centerY</code> returns the y-coordinate of the detected object’s center in pixels, which is an integer between 0 and 240.

```python
# Approach an object until the object's center is
# high enough in the field of view
while True:
    objects = ai_vision_1.take_snapshot(AiVision.ALL_AIOBJS)

    if objects[0].exists:
        if objects[0].centerY < 150:
            drivetrain.drive(FORWARD)
    else:
        drivetrain.stop()
    wait(50, MSEC)
```

### .angle

```{vexcode}
id: v5_ai_vision_vision_object_angle
```

```{vexcode_new}
id: v5_sensing_ai_vision_angle
```

<code>.angle</code> returns the orientation of the detected Color Code or AprilTag ID in degrees, which is an integer between 0 and 359.

```python
# Turn left or right depending on how a
# configured Color Code is rotated
while True:
    box_code = ai_vision_1.take_snapshot(ai_vision_1__BOX_CODE)

    if box_code[0].exists:
        if 50 < box_code[0].angle < 100:
            drivetrain.turn(RIGHT)

        elif 270 < box_code[0].angle < 330:
            drivetrain.turn(LEFT)

        else:
            drivetrain.stop()
    else:
        drivetrain.stop()
    wait(50, MSEC)
```

### .originX

```{vexcode}
id: v5_ai_vision_vision_object_origin_x
```

```{vexcode_new}
id: v5_sensing_ai_vision_originX
```

<code>.originX</code> returns the x-coordinate of the top-left corner of the detected object’s bounding box in pixels, which is an integer between 0 and 320.

```python
# Display if an object is to the left or the right
while True:
    brain.screen.clear_screen()
    brain.screen.set_cursor(1,1)

    objects = ai_vision_1.take_snapshot(AiVision.ALL_AIOBJS)

    if objects[0].exists:
        if objects[0].originX < 120:
            brain.screen.print("To the left!")
        else:
            brain.screen.print("To the right!")
    else:
        brain.screen.print("No objects")
    wait(100, MSEC)
```

### .originY

```{vexcode}
id: v5_ai_vision_vision_object_origin_y
```

```{vexcode_new}
id: v5_sensing_ai_vision_originY
```

<code>.originY</code> returns the y-coordinate of the top-left corner of the detected object’s bounding box in pixels, which is an integer between 0 and 240.

```python
# Display if an object is close or far
while True:
    brain.screen.clear_screen()
    brain.screen.set_cursor(1,1)

    objects = ai_vision_1.take_snapshot(AiVision.ALL_AIOBJS)

    if objects[0].exists:
        if objects[0].originY < 110:
            brain.screen.print("Close")
        else:
            brain.screen.print("Far")
```

### .id

```{vexcode}
id: v5_ai_vision_vision_object_id
```

```{vexcode_new}
id: v5_sensing_ai_vision_id
```

<code>.id</code> returns the ID of the detected AI Classification or AprilTag ID as an integer.

For an AprilTag ID, the <code>.id</code> property represents the detected AprilTag ID number in the range of 0 to 36. For an AI Classification, the <code>.id</code> property corresponds to the predefined ID in the [AI Classifications](#ai-classifications) section.

```python
# Move forward when AprilTag ID 1 is detected
while True:
    apriltags = ai_vision_1.take_snapshot(AiVision.ALL_TAGS)

    if apriltags[0].exists:
        if apriltags[0].id == 1:
            robot.drive(FORWARD)
    else:
        drivetrain.stop()

    wait(50, MSEC)
```

### .score

```{vexcode}
id: v5_ai_vision_vision_object_score
```

```{vexcode_new}
id: v5_sensing_ai_vision_score
```

<code>.score</code> returns the confidence score of the detected AI Classification as an integer between 1 and 100.

A lower score means the sensor is less confident about the detected object, while a higher score means the sensor is more confident.

## Constructors

Constructors are used to manually create <code>AiVision</code>, <code>Colordesc</code>, and <code>Codedesc</code> objects, which are necessary for configuring the AI Vision Sensor outside of VEXcode.

### AiVision

<code>AiVision</code> creates an AI Vision Sensor.

**Usage**

<code>Vision(smartport, sigs)</code>

| Parameters | Description |
|:---------:|:------------|
| <code>smartport</code>    | The Smart Port that the AI Vision Sensor is connected to, written as <code>Ports.PORTx</code> where x is the number of the port.  |
| <code>sigs</code>    | Optional. The name of one or more signatures, separated by commas (<code>,</code>):<ul><li>[Color Signature](#colordesc)</li><li>[Color Code](#codedesc)</li><li><code>AiVision.ALL_TAGS</code> – All AprilTag IDs</li><li><code>AiVision.ALL_AIOBJS</code> – All AI Classifications  |

```python
# Create the Color Signatures
RED_BOX = Colordesc(1, 255, 0, 0, 20, 0.9)
BLUE_BOX = Colordesc(0, 26, 255, 0, 20, 0.9)

# Create the Color Code
RED_BLUE = Codedesc(RED_BOX, BLUE_BOX)

"""
Create an AI Vision Sensor with the following signatures:
- RED_BLUE
- AiVision.ALL_TAGS - for AprilTag IDs
"""
ai_vision_1 = AiVision(Ports.PORT1, RED_BLUE, AiVision.ALL_TAGS)
```

### Colordesc

<code>Colordesc</code> creates a Color Signature. Up to seven different Color Signatures can be stored on an AI Vision Sensor at once.

**Usage:**<br>
<code>Colordesc(index, red, green, blue, hangle, hdsat)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>index</code>   | The <code>Colordesc</code> object's index, from 1 - 7.<br>**Note:** Creating two <code>Colordesc</code> objects with the same index number will cause the second created object to override the first. |
| <code>red</code>     | The red value of the color from 0 to 255. |
| <code>green</code>   | The green value of the color from 0 to 255. |
| <code>blue</code>    | The blue value of the color from 0 to 255. |
| <code>hangle</code>  | The allowable hue variance as a span of degrees on the color wheel (1–40). Higher values permit a wider rotational deviation from the base hue. |
| <code>hdsat</code>  | The allowable saturation deviation, from 0.10 to 1.00. This value represents the fraction of the full saturation range the color may shift within (e.g., 0.10 = ±10% saturation) |

![A circular color wheel displaying a full spectrum of hues labeled with degree values around the perimeter, increasing in 30-degree increments from 0° at the top to 360°.](/_static/img/AiVision/hue_range.png)

```python
"""
Create a Color Signature with the following values:
- index: 1
- red: 255
- green: 0
- blue: 0
- hangle: 20
- hdsat: 0.9
"""
# Create a red Color Signature
RED_BOX = Colordesc(1, 255, 0, 0, 20, 0.9)
```

### Codedesc

<code>Codedesc</code> creates a Color Code. It requires at least two already defined [Color Signatures](#colordesc) in order to be used. Up to eight different Color Codes can be stored on a Vision Sensor at once.

**Usage:**<br>
<code>Codedesc(sig1, sig2, sig3, sig4, sig5)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>sig1</code>   | A previously created [Color Signature](#colordesc). |
| <code>sig2</code>     | A previously created [Color Signature](#colordesc). |
| <code>sig3</code>   | Optional. A previously created [Color Signature](#colordesc). |
| <code>sig4</code>    | Optional. A previously created [Color Signature](#colordesc). |
| <code>sig5</code>  | Optional. A previously created [Color Signature](#colordesc).  |

```python
# Create the Color Signatures
RED_BOX = Colordesc(1, 255, 0, 0, 20, 0.9)
BLUE_BOX = Colordesc(0, 26, 255, 0, 20, 0.9)

# Create a Color Code with the Color Signatures
BOX_CODE = Codedesc(RED_BOX, BLUE_BOX)
```

### Tagdesc

<code>Tagdesc</code> creates an AprilTag ID. You can use it to define identifiable AprilTag IDs, which makes your code clearer and easier to read.

**Usage:**<br>
<code>Tagdesc(id)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>id</code>   | The AprilTag ID to be used. |

```python
# Set AprilTag ID 7 to be the "goal"
goal = Tagdesc(7)
```
