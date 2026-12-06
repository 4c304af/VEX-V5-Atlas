---
title: 3-Wire Devices | VEX V5 - Python API
description: Explore the Python API reference for 3-Wire Devices in VEXcode with VEX V5. Learn how to code sensors, motors, and actuators that connect to the three-pin ports on the V5 Brain.
---

# 3-Wire Devices

3-Wire devices connect to the three-pin ports on the V5 Brain. These devices include sensors, legacy motors, and actuators that communicate using simple analog or digital signals.

Below is a list of available 3-Wire devices:

- [**3-Wire Expander**](expander.md) - A 3-Wire Expander adds additional 3-Wire ports when all of a Brain's built-in ports are in use.
- [**Accelerometer**](accelerometer.md) - Detects acceleration and tilt along multiple axes to measure motion and orientation. The sensor includes a jumper that adjusts sensitivity between **2G** and **6G** ranges.
- [**Addressable LED**](addressable_led.md) - Controls LED strips from a 3-Wire port, allowing individual LEDs to be set to specific colors and patterns.
- [**Analog**](analog.md) - Reads a continuous voltage signal from an analog 3-Wire sensor to report values across a range.
- [**Bumper Switch**](./bumper) -  A spring-loaded switch used for detecting collisions or impacts on the robot.
- [**Digital In**](digital-in.md) - Reads binary input signals (high or low) from external devices such as switches or sensors.
- [**Digital Out**](digital-out.md) - Sends binary output signals (high or low) to control external devices like LEDs or relays.
- [**Encoder**](encoder.md) - Measures the relative rotational position and direction of a shaft to determine speed or distance traveled.
- [**Gyro Sensor**](gyro.md) - The Gyro Sensor measures the heading and the rotation of the robot.
- [**LED Indicator**](led.md) - Controls LED Indicators by turning them on or off.
- [**Light Sensor**](light-sensor.md) - Measures the intensity of ambient light to detect brightness or contrast changes in the robot's environment.
- [**Limit Switch**](limit-switch.md) - A small switch that detects contact with objects or surfaces.
- [**Line Tracker**](line-tracker.md) - Detects differences in light reflection, allowing the robot to follow lines on the field surface.
- [**Motor 393**](../Motion/motor_393.md) - A legacy DC motor from VEX EDR systems.
- [**Object Sensor**](object_sensor.md) - Uses infrared reflection to detect whether an object is nearby, returning a digital signal when something is within range.
- [**Potentiometer**](potentiometer.md) - Measures the angular position of a rotating shaft or mechanism. The sensor supports 270 degrees of rotation.
- [**V5 Pneumatics**](../Pneumatics/index.md) - Control the V5 Pneumatic Solenoid.
- [**Pulse Width Modulation (PWM)**](pwm.md) - Outputs a pulse-width-modulated control signal through a 3-Wire port to drive legacy motor controllers or servos.
- [**Range Finder**](range-finder.md) - Uses ultrasonic sound waves to measure the distance between the sensor and nearby objects.
- [**Servo Motor**](../Motion/servo_motor.md) - A position-controlled motor used to rotate mechanisms to specific angles.
- [**Victor Motor**](../Motion/victor_motor.md) - A legacy motor controller that takes a 3-Wire PWM signal from the Brain to control VEXpro/EDR DC motors that can't plug directly into Smart Ports.

These devices connect to one of eight 3-Wire ports (<code>a</code> through <code>h</code>) on the [V5 Brain](../Brain.md) or a [3-Wire Expander](expander.md). When constructing a 3-Wire device, pass the correct port as the <code>port</code> argument:

- On the [V5 Brain](../Brain.md), ports are accessed through <code>brain.three_wire_port</code> (for example, <code>brain.three_wire_port.a</code>).
- On a [3-Wire Expander](expander.md), ports are accessed directly from the expander instance (for example, <code>expander.a</code>).

```python
# Connect a Gyro Sensor to the Brain's E port
gyro_sensor = Gyro(brain.three_wire_port.e)

# Connect a Line Tracker to the 3-Wire Expander's C port
line_tracker = Line(expander.c)
```

```{toctree}
:caption: 3-Wire Devices
:titlesonly: true
:hidden:

./accelerometer
./analog
./addressable_led
./bumper
./digital-in
./digital-out
./encoder
./gyro
./led
./light-sensor
./limit-switch
./line-tracker
./object_sensor
./potentiometer
./pwm
./range-finder
./expander
```
