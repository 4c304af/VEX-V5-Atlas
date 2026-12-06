---
title: V5 Robot Battery | VEX V5 - Python API
description: Explore the Python API reference for the V5 Robot Battery used in VEXcode with VEX V5. Find detailed descriptions for its methods, parameters, and usages.
---

```{highlight} python
:linenothreshold: 5
```

# V5 Robot Battery

```{contents}
:local: true
```

## Introduction

The V5 Robot Battery is a Lithium Ion battery designed to maximize motor performance.

If you're encountering issues with your V5 Robot Battery, you can use the V5 Battery Medic to assess the health and status of your V5 Robot Battery. Go to [Using the V5 Battery Medic](https://kb.vex.com/hc/en-us/articles/360035590212-Using-the-V5-Battery-Medic) for a guide on how to use the V5 Firmware Utility to access the V5 Battery Medic.

Below is a list of available methods:

- [<code>voltage</code>](#voltage) — Returns the battery voltage.
- [<code>current</code>](#current) — Returns the battery current draw.
- [<code>capacity</code>](#capacity) — Returns the remaining battery capacity.
- [<code>temperature</code>](#temperature) – Returns the average temperature of the battery.

For information on constructing a Brain to gain access to the <code>battery</code> methods, see [Brain](../Brain.md).


## voltage

```{vexcode}
id: v5_sensing_battery_voltage
```

```{vexcode_new}
id: v5_sensing_battery_voltage
```

Voltage is the electrical pressure supplied to the battery. <code>voltage</code> returns the voltage of the battery as a decimal [(float)](../Logic/Variables.md#float), which can help you check whether the battery is charged enough for the robot to run reliably.

**Usage:**<br>
<code>brain.battery.voltage(units)</code>

| Parameters | Description |
|:-|--|
| <code>units</code> | Optional. The unit to represent the voltage: <code>VoltageUnits.MV</code> (default) – Millivolts, from 10,000 to 14,400, or <code>VoltageUnits.VOLT</code> – Volts, from 10.0 to 14.4 |

## current

```{vexcode}
id: v5_sensing_battery_current
```

```{vexcode_new}
id: v5_sensing_battery_current
```

Current is how much electrical flow the robot is using from the battery. <code>current</code> returns the electrical current drawn from the battery in amps as a decimal [(float)](../Logic/Variables.md#float), which can help you see how hard the robot is working or whether motors may be under extra load, ranging from 0.0 to 20.0 Amps. 

**Usage:**<br>
<code>brain.battery.current()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |


## capacity

```{vexcode}
id: v5_sensing_battery_level
```

```{vexcode_new}
id: v5_sensing_battery_level
```

<code>capacity</code> returns the remaining battery level, as a percentage from 0% to 100%.

**Usage:**<br>
<code>brain.battery.capacity()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

## temperature

<code>temperature</code> returns the average temperature of the battery. The operating temperature range for the battery is approximately <code>20°C</code> (<code>68°F</code>) to <code>70°C</code> (<code>158°F</code>).

**Usage:**<br>
<code>brain.battery.temperature(units)</code>

| Parameters | Description |
|:-|--|
| <code>units</code> | Optional. The temperature unit: <code>TemperatureUnits.CELSIUS</code> (default), or s <code>TemperatureUnits.FAHRENHEIT</code> |
