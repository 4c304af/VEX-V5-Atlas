---
title: SD Card | VEX V5 - Python API
description: Explore the Python API reference for using an SD card with VEX V5. Find detailed descriptions for methods, parameters, and usages.
---

```{highlight} python
:linenothreshold: 5
```

# SD Card

```{contents}
:local: true
```

## Introduction

Using an SD card with VEX V5 enables you to store and access files on a removable SD card inserted into the Brain's SD card slot. Whether you're saving sensor data or loading custom images, these methods provide full control over file operations. The removable SD card allows you to easily transfer data between your Brain and computer.

The V5 Brain requires an SD card no larger than 32GB, formatted as FAT32. SD cards larger than 32GB use exFAT formatting by default, which is not compatible with the V5 Brain. Ensure your SD card is properly formatted to FAT32 before use.

All files must be placed in the root folder of the SD card to be accessible.

For the examples below, the [constructed Brain](Brain.md#brain-1) includes access to the SD card methods and will be used in all subsequent examples throughout this API documentation when referring to those methods.

Below is a list of all methods:

**Actions – Perform file operations and display images from the SD card.**
- [<code>loadfile</code>](#loadfile) – Loads a file from the SD card into a bytearray.
- [<code>savefile</code>](#savefile) – Saves a bytearray onto the SD card.
- [<code>appendfile</code>](#appendfile) – Appends a bytearray to an existing file.
- [<code>draw_image_from_file</code>](#draw-image-from-file) – Displays a Bitmap Image from the SD card.

**Getters – Return SD card and file information.**
- [<code>is_inserted</code>](#is_inserted) – Returns a Boolean indicating whether an SD card is inserted into the Brain. 
- [<code>filesize</code>](#filesize) – Returns the size of a file in bytes.
- [<code>size</code>](#size) – Returns the size of a file in bytes.
- [<code>exists</code>](#exists) – Returns a Boolean indicating whether a file is found on the SD card.

For information on constructing a Brain to gain access to the <code>sdcard</code> methods, see [Brain](Brain.md#brain-1).

## Actions

### loadfile
<code>loadfile</code> loads a file from the SD card into a bytearray.

**Usage:**<br>
<code>brain.sdcard.loadfile(filename, buffer)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>filename</code> | The name of the file to load as a string. The file's name must include the file extension. |
| <code>buffer</code> | Optional. An existing bytearray to load the file’s content into. If the existing bytearray is larger, its contents will be overwritten. If the existing bytearray is smaller, the method may not load all data. By default, a new bytearray will be returned if no buffer is provided. |

```python
# Check for SD card and show a file's text
if brain.sdcard.is_inserted():
    # Save new text to a file
    brain.sdcard.savefile("Note.txt", bytearray("VEX"))
    # Load the file and print it
    data = brain.sdcard.loadfile("Note.txt")
    brain.screen.print(data.decode("utf-8"))
else:
    brain.screen.print("Insert SD card")
```

### savefile
<code>savefile</code> saves a bytearray onto the SD card.

**Usage:**<br>
<code>brain.sdcard.savefile(filename, buffer)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>filename</code> | The name of the file to save as a string. The file's name must include the file extension. If the file already exists, it will be overwritten. If the file doesn't exist, a new file will be created. |
| <code>buffer</code> | Optional. A bytearray to write into the file. |


```python
# Check for SD card and show a file's text
if brain.sdcard.is_inserted():
    # Save new text to a file
    brain.sdcard.savefile("Note.txt", bytearray("VEX"))
    # Load the file and print it
    data = brain.sdcard.loadfile("Note.txt")
    brain.screen.print(data.decode("utf-8"))
else:
    brain.screen.print("Insert SD card")
```

### appendfile
<code>appendfile</code> appends a bytearray to an existing file, adding new data to the end of the file without altering the current contents.

**Usage:**<br>
<code>brain.sdcard.appendfile(filename, buffer)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>filename</code> | The name of the file to append as a string. The file's name must include the file extension. |
| <code>buffer</code> | A bytearray containing the data to append. |

```python
# Add more text and display file size
if brain.sdcard.exists("Note.txt"):
    brain.sdcard.appendfile("Note.txt", bytearray("code"))
    size = brain.sdcard.size("Note.txt")
    brain.screen.print("Size: ")
    brain.screen.print(size)
```

(draw-image-from-file)=
### draw_image_from_file

<code>draw_image_from_file</code> displays a Bitmap Image (BMP) stored on the SD card.

<code>.bmp</code> files are limited to 5120 pixels and 6KB in size.

**Note:** The V5 Brain only supports displaying <code>.bmp</code> files. 8-bit RLE encoding is recommended to minimize file size.

**Usage**<br>
<code>brain.screen.draw_image_from_file(filename, x, y)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>filename</code> | The filename of the image. |
| <code>x</code> | The x coordinate for the top-left corner of the image on the screen. |
| <code>y</code> | The y coordinate for the top-left corner of the image on the screen. |

```python
# Draw a bmp file on the Brain's screen at coordinate 0, 0
brain.screen.draw_image_from_file('test_image.bmp', 0, 0)
```

## Getters

### is_inserted
<code>is_inserted</code> returns a Boolean indicating whether an SD card is currently inserted into the Brain. 
- <code>True</code> - The Brain has an SD card inserted.
- <code>False</code> - The Brain does not have an SD card inserted.

**Usage:**<br>
<code>brain.sdcard.is_inserted()</code>

| Parameters | Description |
|:-|--|
|  | This method has no parameters. |

```python
# Check for SD card and show a file's text
if brain.sdcard.is_inserted():
    # Save new text to a file
    brain.sdcard.savefile("Note.txt", bytearray("VEX"))
    # Load the file and print it
    data = brain.sdcard.loadfile("Note.txt")
    brain.screen.print(data.decode("utf-8"))
else:
    brain.screen.print("Insert SD card")
```

### filesize
<code>filesize</code> returns the size of a file in bytes.

**Usage:**<br>
<code>brain.sdcard.filesize(filename)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>filename</code> | The name of the file as a string. The file's name must include the file extension. |

```python
# Add more text and display file size
if brain.sdcard.exists("Note.txt"):
    brain.sdcard.appendfile("Note.txt", bytearray("code"))
    size = brain.sdcard.filesize("Note.txt")
    brain.screen.print("Size: ")
    brain.screen.print(size)
```

### size
<code>size</code> returns the size of a file in bytes.

**Usage:**<br>
<code>brain.sdcard.size(filename)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>filename</code> | The name of the file as a string. The file's name must include the file extension. |

```python
# Add more text and display file size
if brain.sdcard.exists("Note.txt"):
    brain.sdcard.appendfile("Note.txt", bytearray("code"))
    size = brain.sdcard.size("Note.txt")
    brain.screen.print("Size: ")
    brain.screen.print(size)
```

### exists
<code>exists</code> returns a Boolean indicating whether a file is found on the SD card. 
- <code>True</code> - The file is on the SD card.
- <code>False</code> - The file is not on the SD card.

**Usage:**<br>
<code>brain.sdcard.exists(filename)</code>

| Parameters | Description |
| :----------------: | :-------------------------------------- |
| <code>filename</code> | The name of the file as a string. The file's name must include the file extension. |

```python
# Add more text and display file size
if brain.sdcard.exists("Note.txt"):
    brain.sdcard.appendfile("Note.txt", bytearray(" World"))
    size = brain.sdcard.size("Note.txt")
    brain.screen.print("Size: ")
    brain.screen.print(size)
```