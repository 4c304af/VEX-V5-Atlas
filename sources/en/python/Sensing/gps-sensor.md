---
title: GPS Sensor | VEX V5 - Python API
description: Explore the Python API reference for the GPS (Game Positioning System) Sensor used in VEXcode with VEX V5. Find detailed descriptions for its methods and usages.
---

```{highlight} python
:linenothreshold: 5
```

# GPS Sensor

```{contents}
:local: true
```

## Introduction

The **V5 GPS (Game Positioning System™)** Sensor provides accurate position and orientation tracking for a robot on the VEX Field. It uses the GPS Field Code around the Field’s perimeter to calculate the robot’s X and Y coordinates and heading in real time.

The GPS Sensor returns the robot’s position using a reference point automatically calculated from the offsets entered when configuring the GPS Sensor in the Devices window.

For more information about the GPS Sensor, read [Using the GPS Sensor with VEX V5](https://kb.vex.com/hc/en-us/articles/360061932711-Using-the-GPS-Sensor-with-VEX-V5) in the VEX Library.

The reference point acts as the GPS Sensor’s own (0, 0) position where all coordinates, headings, and movements returned by GPS methods are relative to this configured point.

![The VEX V5 GPS Sensor.](/_static/img/sensing/gps.png)

This page uses <code>gps_sensor</code> as the example GPS Sensor name. Replace it with your own configured name as needed.

Below is a list of available methods:  
- [<code>calibrate</code>](#calibrate) – Calibrates the GPS Sensor to set its heading as the current drivetrain heading.
- [<code>set_origin</code>](#set-origin) – Sets the position of the reference point on the robot.
- [<code>set_location</code>](#set-location) – Sets both the reference point's position and heading on the Field.  
- [<code>x_position</code>](#x-position) – Returns the reference point's x coordinate on the Field.  
- [<code>y_position</code>](#y-position) – Returns the reference point's y coordinate on the Field.  
- [<code>heading</code>](#heading) – Returns the reference point's heading based on the Field orientation.  
- [<code>acceleration</code>](#acceleration) – Returns the robot's acceleration on a selected axis.  
- [<code>gyro_rate</code>](#gyro-rate) – Returns the robot's rotational speed on a selected axis.  
- [<code>orientation</code>](#orientation) – Returns the robot's roll, pitch, or yaw orientation in degrees.  
- [<code>quality</code>](#quality) – Returns the signal strength of the GPS Sensor.
- [<code>changed</code>](#changed) – Registers a function to be called whenever the GPS Sensor detects a change in heading.

**Constructor – Manually initialize a GPS Sensor.**
- [<code>Gps</code>](#gps) – Creates a GPS Sensor.

## calibrate

```{vexcode}
id: v5_sensing_gps_calibrate
```

```{vexcode_new}
id: v5_sensing_gps_calibrate
```

<code>calibrate</code> calibrates the reference point, setting its configured heading as the current drivetrain heading. During this time, the robot must remain completely still as movement during calibration will produce inaccurate results.

**Usage:**<br>
<code>gps_sensor.calibrate()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## set_origin

```{vexcode_new}
id: v5_sensing_gps_set_origin
```

<code>set_origin</code> sets the position of the reference point on the robot manually. This can be done so to manually set a GPS Sensor's location on a robot instead of doing so in the configuration settings.

**Usage:**<br>
<code>gps_sensor.set_origin(x, y, distance_units)</code>

| Parameters | Description |
|:-|--|
| x | The x coordinate of the reference point on the robot. |
| y | The y coordinate of the reference point on the robot. |
| distance_units | The unit of measurement for the x and y coordinates:<ul><li><code>MM</code> – millimeters</li><li><code>INCHES</code></li></ul> |

```python
# GPS Sensor is mounted 25mm forward
# from the reference point on a robot

gps.set_origin(0, 25, MM)
```

## set_location

```{vexcode}
id: v5_sensing_gps_set_location
```

```{vexcode_new}
id: v5_sensing_gps_set_location
```

<code>set_location</code> sets the position and heading of the reference point on the Field manually. This can be done to help reduce inaccuracies if the GPS Sensor is too close to the Field's walls on startup to get a sufficient amount of the GPS Field Code in its view.

![A top-down view of the VEX V5 field showing the sensor looking at the Field Code on the sides of the field.](/_static/img/sensing/set_gps_location_field.png)

**Usage:**<br>
<code>gps_sensor.set_location(x, y, distance_units, heading, heading_units)</code>

| Parameters | Description |
|:-|--|
| x | The x coordinate of the reference point on the Field. |
| y | The y coordinate of the reference point on the Field. |
| distance_units | The unit of measurement for the x and y coordinates:<ul><li><code>MM</code> – millimeters</li><li><code>INCHES</code></li></ul> |
| heading | The heading the reference point is facing relative to the absolute Field heading from 0 to 359.9 degrees. |
| heading_units | The unit of measurement for the heading:<code>DEGREES</code> |

## x_position

```{vexcode}
id: v5_sensing_gps_position
```

```{vexcode_new}
id: v5_sensing_gps_x_position
```

<code>x_position</code> returns the reference point's x coordinate on the Field.  

**Usage:**<br>
<code>gps_sensor.x_position(units)</code>

| Parameters | Description |
|:-|--|
| unit | The unit of measurement:<ul><li><code>MM</code> – millimeters</li><li><code>INCHES</code></li></ul> |


## y_position

```{vexcode}
id: v5_sensing_gps_position
```

```{vexcode_new}
id: v5_sensing_gps_y_position
```

<code>y_position</code> returns the reference point's y coordinate on the Field.  

**Usage:**<br>
<code>gps_sensor.y_position(units)</code>

| Parameters | Description |
|:-|--|
| unit | The unit of measurement:<ul><li><code>MM</code> – millimeters</li><li><code>INCHES</code></li></ul> |

## heading

```{vexcode}
id: v5_sensing_gps_heading
```

```{vexcode_new}
id: v5_sensing_gps_heading
```

<code>heading</code> returns the reference point's heading based on the Field's orientation from 0 to 359.9 degrees.  

The heading corresponds to the absolute Field heading, which is a range of 0º to 359.9º in the clockwise direction. The 0º is in the 12 o’clock position.

![A top-down view of the VEX V5 field showing the degrees around the field.](/_static/img/sensing/field_headings.png)

**Usage:**<br>
<code>gps_sensor.heading()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## acceleration

```{vexcode}
id: v5_sensing_gps_acceleration
```

```{vexcode_new}
id: v5_sensing_gps_acceleration
```

<code>acceleration</code> returns the robot's acceleration on a specified axis from -4.0 to 4.0 Gs.

**Usage:**<br>
<code>gps_sensor.acceleration(axis)</code>

| Parameters | Description |
|:-|--|
| axis | Which axis to use:<ul><li><code>AxisType.XAXIS</code></li><li><code>AxisType.YAXIS</code></li><li><code>AxisType.ZAXIS</code></li></ul> |

## gyro_rate

```{vexcode}
id: v5_sensing_gps_gyro_rate
```

```{vexcode_new}
id: v5_sensing_gps_gyro_rate
```

<code>gyro_rate</code> returns the robot's rotational speed on a selected axis.  

**Usage:**<br>
<code>gps_sensor.gyro_rate(axis, units)</code>

| Parameters | Description |
|:-|--|
| axis | Which axis to use:<ul><li><code>AxisType.XAXIS</code></li><li><code>AxisType.YAXIS</code></li><li><code>AxisType.ZAXIS</code></li></ul> |
| units | The unit of measurement:<ul><li><code>VelocityUnits.DPS</code> – degrees per second, from -1000 to 1000</li><li><code>VelocityUnits.RPM</code> – revolutions per minute, from -167 to 167</li></ul> |

## orientation

```{vexcode}
id: v5_sensing_gps_orientation
```

```{vexcode_new}
id: v5_sensing_gps_orientation
```

<code>orientation</code> returns the robot's roll, pitch, or yaw orientation in degrees.  

**Usage:**<br>
<code>gps_sensor.orientation(axis, units)</code>

| Parameters | Description |
|:-|--|
| axis | Which orientation to use:<ul><li><code>OrientationType.ROLL</code></li><li><code>OrientationType.PITCH</code></li><li><code>OrientationType.YAW</code></li></ul> |
| units | The unit of measurement:<code>DEGREES</code> |

## quality

```{vexcode}
id: v5_sensing_gps_signal_quality
```

```{vexcode_new}
id: v5_sensing_gps_signal_quality
```

<code>quality</code> returns the signal strength of the GPS Sensor as a percent.

| Possible Values | Description |
|:--------------:|-------------|
| 100 | All reported positional and heading data from the GPS Sensor is valid. |
| ~90 | Any positional data is no longer being calculated by capturing information from the GPS Field Code, but rather through alternative means. |
| 0 - 80 | Only GPS Sensor heading values are valid, but as more time goes by where a GPS Sensor is not scanning enough of the GPS Field Code to accurately determine position and heading information, the reported signal quality will continue to drop until 0, where any GPS Sensor data is effectively frozen and no longer valid. |

**Usage:**<br>
<code>gps_sensor.quality()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## changed

```{vexcode}
id: v5_events_when_gps_heading_changed
```

```{vexcode_new}
id: v5_sensing_gps_changed
```

<code>changed</code> registers a function to be called whenever the GPS Sensor detects a change in heading.

**Usage:**<br>
<code>gps_sensor.changed(callback, arg)</code>

| Parameters | Description                                                  |
|:------------:|--------------------------------------------------------------|
| <code>callback</code> | A previously defined [function](../Logic/Functions.md) that executes when the GPS Sensor's heading changes. |
| <code>arg</code> | Optional. A tuple containing arguments to pass to the callback function. See [Using Functions with Parameters](../Logic/Functions.md#functions-with-parameters) for more information.|    

```python
def my_function():
  brain.screen.print("GPS heading changed")

# Call my_function whenever gps_sensor's heading changes
gps_sensor.changed(my_function)
```

## Constructor

Constructors are used to manually create <code>Gps</code> objects, which are necessary for configuring a GPS Sensor outside of VEXcode.

### Gps

<code>Gps</code> creates a GPS Sensor.

**Usage:**<br>
<code>Gps(smartport)</code>

| Parameter | Description |
|:---------:|:------------|
| <code>smartport</code>    | The Smart Port that the GPS Sensor is connected to, written as <code>Ports.PORTx</code> where x is the number of the port.  |

```python
# Create a GPS Sensor in Port 10
gps_sensor = Gps(Ports.PORT10)
```