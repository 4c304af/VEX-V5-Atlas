---
title: Pneumatics | VEX V5 - Python API
description: Explore the Python API reference for the Pneumatics for VEX V5.
---

```{highlight} cpp
:linenothreshold: 5
```

# Pneumatics

The Pneumatics category covers how to use the Pneumatics with VEX V5. There are three ways to use the Pneumatics:

- [**Three Wire Digital-Out**](../3-wire/digital-out.md) (Preferred Method) -  Control pneumatic solenoids using a 3-Wire Digital Out port using the VEX V5 Pneumatics Kit.
- [**V5 Pneumatics**](v5_pneumatics.md) - Control **V5** pneumatic cylinders and solenoids.
- [**CTE Pneumatics**](cte_pneumatics.md) - Control **CTE** pneumatic cylinders and solenoids.<br><code>from cte import *</code> must be included at the beginning of your project for this to work.

```{toctree}
:caption: Related Classes
:titlesonly: true
:hidden:

./v5_pneumatics
./cte_pneumatics
```
