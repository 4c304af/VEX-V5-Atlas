---
title: Optical Sensor | VEX V5 - Python API
description: Explore the Python API reference for the Optical Sensor used in VEXcode with VEX V5. Find detailed descriptions for its methods and usages.
---

```{highlight} python
:linenothreshold: 5
```

# Optical Sensor

```{contents}
:local: true
```

## Introduction

The **V5 Optical Sensor** detects the color, brightness, and presence of nearby objects using a combination of an RGB color sensor and proximity sensor. It can also use its built-in LED to illuminate objects for more accurate detection.

![The VEX V5 Optical Sensor.](/_static/img/sensing/optical.png)

This page uses <code>optical_sensor</code> as the example Optical Sensor name. Replace it with your own configured name as needed.

Below is a list of available methods:
- [<code>set_light</code>](#set-light) – Turns the Optical Sensor’s LED on or off.
- [<code>set_light_power</code>](#set-light-power) – Sets the Optical Sensor's light power level.
- [<code>is_near_object</code>](#is-near-object) – Returns whether the Optical Sensor detects an object within range.
- [<code>color</code>](#color) – Returns the color detected by the Optical Sensor.
- [<code>brightness</code>](#brightness) – Returns the amount of light reflected from the object.
- [<code>hue</code>](#hue) – Returns the hue detected by the Optical Sensor.
- [<code>object_detected</code>](#object-detected) – Registers a function to be called when the Optical Sensor detects an object.
- [<code>object_lost</code>](#object-lost) – Registers a function to be called when the Optical Sensor loses an object.

**Constructor – Manually initialize an Optical Sensor.**
- [<code>Optical</code>](#optical) – Creates an Optical Sensor.

## set_light

```{vexcode}
id: v5_sensing_optical_set_light
```

```{vexcode_new}
id: v5_sensing_optical_set_light
```

<code>set_light</code> turns the Optical Sensor’s LED on or off. This can help increase the sensor's accuracy when detecting colors.

**Usage:**<br>
<code>optical_sensor.set_light(state)</code>

| Parameters | Description |
|:-|--|
| state | Sets the LED on or off. <code>LEDStateType.ON</code> turns the light on at 100% [brightness](#set-light-power). <code>LEDStateType.OFF</code> turns it off. |

```python
# Turn on the sensor's LED
optical_sensor.set_light(LEDStateType.ON)
```

## set_light_power

```{vexcode}
id: v5_sensing_optical_set_light_power
```

```{vexcode_new}
id: v5_sensing_optical_set_light_power
```

<code>set_light_power</code> sets the brightness of the Optical Sensor's LED. The light can help the Optical Sensor detect objects and colors more clearly.

If the Optical Sensor's light is off, setting the light power above 0% will turn the light on.

If the Optical Sensor's light is on, setting the light power at 0% will turn the light off.

A higher percentage makes the light brighter. A lower percentage makes the light dimmer. 

**Usage:**<br>
<code>optical_sensor.set_light_power(percent, units)</code>

| Parameters | Description |
|:-|--|
| percent | The brightness to set the LED to as a whole number. |
| units | Optional. The unit to represent the brightness: <code>PERCENT</code> |

```python
# Turn on the sensor's light at half brightness
optical_sensor.set_light_power(50, PERCENT)
```

## is_near_object

```{vexcode}
id: v5_sensing_optical_found_object
```

```{vexcode_new}
id: v5_sensing_optical_is_near_object
```

<code>is_near_object</code> returns a Boolean indicating whether or not the Optical Sensor detects an object within range.

- <code>True</code> – The Optical Sensor detects an object.
- <code>False</code> – The Optical Sensor does not detect an object.

**Usage:**<br>
<code>optical_sensor.is_near_object()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

```python
# Drive forward until an object is found
drivetrain.drive(FORWARD)
while not optical_sensor.is_near_object():
  pass
drivetrain.stop()
```

## color

```{vexcode}
id: v5_sensing_optical_detect
```

```{vexcode_new}
id: v5_sensing_optical_color
```

<code>color</code> returns an instance of a [<code>Color</code> class](../Logic/Color_objects.md#predefined-color), based on the detected hue value. These can be compared to predefined <code>Color</code> objects to create conditional statements.

Possible colors are:
- <code>Color.BLACK</code>
- <code>Color.WHITE</code>
- <code>Color.RED</code> - A hue value between 340° - 20°
- <code>Color.GREEN</code> - A hue value between 80° - 140°
- <code>Color.BLUE</code> - A hue value between 200° - 240°
- <code>Color.YELLOW</code> - A hue value between 40° - 60°
- <code>Color.ORANGE</code> - A hue value between 20° - 40°
- <code>Color.PURPLE</code> - A hue value between 240° - 280°
- <code>Color.CYAN</code> - A hue value between 140° - 200°

**Note:** The Optical Sensor is looking for hue ranges that match the specified color. For detecting specific hue ranges, see [<code>hue</code>](#hue).

**Usage:**<br>
<code>optical_sensor.color()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

```python
# Drive forward until red is found
drivetrain.drive(FORWARD)
while not optical_sensor.color() == Color.RED:
  pass
drivetrain.stop()
```

## brightness

```{vexcode}
id: v5_sensing_optical_brightness
```

```{vexcode_new}
id: v5_sensing_optical_brightness
```

<code>brightness</code> returns the amount of light reflected from the object as a decimal ([<code>float</code>](../Logic/Variables.md#float)) representing a percent.

A higher percentage means more light is reflected back to the Optical Sensor. A lower percentage means less light is reflected back.

**Usage:**<br>
<code>optical_sensor.brightness()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## hue

```{vexcode}
id: v5_sensing_optical_hue
```

```{vexcode_new}
id: v5_sensing_optical_hue
```

<code>hue</code> returns the hue value of the detected color as a decimal ([<code>float</code>](../Logic/Variables.md#float)) from 0 to 359.

Hue is a way to describe color using numbers around a color wheel.

![The VEX Color Wheel showing the degrees of colors around a circle, with red at 0 degrees and transitioning through the rainbow as the value increases.](/_static/img/sensing/color-wheel.jpg)

**Usage:**
<code>optical_sensor.hue()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

```python
# Look for the color pink using hue
while True:
  brain.screen.clear_screen()
  brain.screen.set_cursor(1, 1)

  if 300 < optical_sensor.hue() < 359:
    brain.screen.print("This is pink!")
  else:
    brain.screen.print("No pink detected!")

```

## object_detected

```{vexcode_new}
id: v5_sensing_optical_object_detected
```

<code>object_detected</code> registers a function to be called whenever the Optical Sensor detects a new object.

**Usage:**<br>
<code>optical_sensor.object_detected(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](/home/python/Logic/Functions.md) that executes when the Optical Sensor detects a new object. |
| <code>arg</code> | Optional. A [tuple](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Using Functions with Parameters](/home/python/Logic/Functions.md#functions-with-parameters) for more information.|    

```python
def my_function():
  brain.screen.print("Optical Sensor detected an object")

# Call my_function whenever optical_sensor detects an object
optical_sensor.object_detected(my_function)
```

## object_lost

```{vexcode_new}
id: v5_sensing_optical_object_lost
```

<code>object_lost</code> registers a function to be called whenever the Optical Sensor loses a detected object.

**Usage:**<br>
<code>optical_sensor.object_lost(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](/home/python/Logic/Functions.md) that executes when the Optical Sensor loses a detected object. |
| <code>arg</code> | Optional. A [tuple](../Logic/Variables.md#tuple) containing arguments to pass to the callback function. See [Using Functions with Parameters](/home/python/Logic/Functions.md#functions-with-parameters) for more information.|    

```python
def my_function():
  brain.screen.print("Optical Sensor lost an object")

# Call my_function whenever optical_sensor loses an object
optical_sensor.object_lost(my_function)
```

## Constructor

Constructors are used to manually create <code>Optical</code> objects, which are necessary for configuring an Optical Sensor outside of VEXcode.

### Optical

<code>Optical</code> creates an Optical Sensor.

**Usage:**<br>
<code>Optical(smartport)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>smartport</code>    | The Smart Port that the Optical Sensor is connected to, written as <code>Ports.PORTx</code> where x is the number of the port.  |

```python
# Create an Optical Sensor in Port 10
optical_sensor = Optical(Ports.PORT10)
```