---
title: Sound | VEX V5 - Python API
description: Explore the Python API reference for the Sound category with VEX V5. Find detailed descriptions for methods, parameters, and usage examples to play sounds through the computer running VEXcode that the V5 Brain is connected to.
---

```{highlight} python
:linenothreshold: 5
```

# Sound

```{contents}
:local: true
```

## Introduction

The Sound methods play built-in VEXcode sounds through the computer running VEXcode that the V5 Brain is connected to.

Below is a list of all methods:

**Actions — Play sounds.**
- [<code>play_vexcode_sound</code>](#play-vexcode-sound) — Play a built-in VEXcode sound through the computer.

## Actions

(play-vexcode-sound)=
### play_vexcode_sound

```{vexcode_new}
id: v5_sound_play
```

<code>play_vexcode_sound</code> plays a built-in VEXcode sound through the computer running VEXcode that the V5 Brain is connected to.

**Usage:**<br>
<code>play_vexcode_sound(sound)</code>

| Parameter | Description |
|:--|:--|
| <code>sound</code> | The sound to play: <code>"game over"</code>. |

```python
# Play the game over sound
play_vexcode_sound("game over")
```
