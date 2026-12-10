# PrintPalette

<img width="512" height="512" alt="PrintPalette Logo" src="https://github.com/user-attachments/assets/be7c37ad-a735-47a8-87ea-685d6eb9c67c" />

**A simple, firmware-independent filament colour indicator for multi-tool 3D printers.**

PrintPalette uses addressable RGB LEDs controlled by [WLED](https://kno.wled.ge/) to show the filament colours assigned to each tool, extruder, lane or channel in a multi-colour print.

Whether you're using a Bambu Lab AMS, Prusa MMU, ERCF, Box Turtle or another multi-filament system, PrintPalette helps you identify which colour belongs in each position before loading your printer.

## What is PrintPalette?

When preparing a multi-colour print, it's not always easy to remember which filament colour has been assigned to each tool or channel. This can become particularly confusing if you don't preload your printer or filament management system before painting and slicing your model.

PrintPalette solves this by reading the colour information from your sliced G-code and displaying those colours on a corresponding set of LED segments.

Each LED segment represents a tool or filament position. When you slice a model or select a G-code file, PrintPalette sends the relevant colours to your WLED device, giving you a quick visual reference when loading your filaments.

**PrintPalette is not tied to a particular printer, slicer or firmware.** It uses WLED to control the LEDs, making it suitable for a wide range of multi-tool and multi-filament setups.

## Features

- **Visual filament identification** – Display the assigned filament colours for each tool or channel.
- **Multiple printer systems** – Suitable for Bambu Lab AMS, Prusa MMU, ERCF, Box Turtle and other multi-filament systems.
- **WLED integration** – Uses inexpensive ESP8266 or ESP32 devices with addressable RGB LEDs.
- **Slicer integration** – Automatically update the LEDs when slicing a model.
- **Standalone Windows application** – Select an existing G-code file and send its colours to WLED.
- **Multi-printer support** – The optional watcher can monitor multiple G-code folders and send colours to different WLED devices.

## How does it work?

PrintPalette reads the filament colour information stored in your sliced G-code and sends the colours to your WLED device.

Your WLED LED strip is divided into segments, with each segment representing a tool or filament position on your printer.

For example, an eight-LED strip could be configured with four segments, using two LEDs per tool.

When a print is sliced, PrintPalette clears the previous colours and updates the LEDs to match the new print.

## Ways to use PrintPalette

There are currently three ways to use PrintPalette, depending on your workflow.

### 1. Slicer post-processing

The post-processing script runs automatically as part of the slicing process. Once slicing has finished, the script reads the filament colour information and updates your WLED device.

Supported slicer workflows:

- **OrcaSlicer**
- **Bambu Studio**

The same cross-compatible Python script is intended to support both slicers.

You'll need Python installed on your computer to use this method.

[View Slicer Setup Guide](Slicer_Setup.md)

### 2. PrintPalette Windows App

Prefer not to use a post-processing script, or already have G-code files prepared?

The standalone Windows application lets you select an existing G-code file and send its filament colours to WLED.

Features include:

- Manually select a G-code file.
- Set and remember your WLED IP address.
- Clear the LED slots when required.
- Light and dark application themes.

The application is particularly useful if you use a different slicer or want to update the LEDs from an already-sliced file.

[View App Setup Guide](App_Setup.md)

### 3. Multi-printer G-code Watcher

The optional watcher provides an automated way to manage multiple printers.

It monitors selected folders for new G-code files and runs the PrintPalette script when a new file is detected.

Each monitored folder can be assigned its own WLED IP address, allowing one computer to manage multiple printers and their LED indicators.

The watcher can also be packaged as a standalone Windows executable and configured to start automatically with Windows.

[View Watcher Setup Guide](WatcherScript.md)

## Getting Started

PrintPalette requires a WLED-compatible device and addressable RGB LEDs.

A basic setup consists of:

- An ESP8266 or ESP32 device running WLED.
- An addressable RGB LED strip or PCB.
- A suitable power supply for your LEDs.
- A computer running your chosen PrintPalette workflow.

### Step 1 – Set up WLED

Install WLED on your ESP8266 or ESP32 device and configure the LED count and segments to match the number of tools or filament positions on your printer.

You'll also need to create the default OFF preset used by PrintPalette to clear the LEDs.

[**WLED Setup Guide**](WLED_Setup.md)

### Step 2 – Choose your PrintPalette workflow

Choose the method that best suits your setup:

- [Slicer Setup](Slicer_Setup.md)
- [Windows App Setup](App_Setup.md)
- [Watcher Setup](WatcherScript.md)

You can use the slicer script or the standalone application independently. The watcher is an optional extension for managing multiple printers.

## Hardware and LED Mounting

PrintPalette is designed to be flexible. You can use a simple LED strip, a custom PCB or another addressable RGB LED arrangement.

The number of LEDs does not need to match the number of tools. For example, you could use two or more LEDs per tool to make the colours easier to identify.

I've deliberately avoided enforcing a particular mounting design, as every printer and setup is different.

If you've created a useful PrintPalette mount, feel free to share it. I'd be happy to add links to community designs here.

## Contributing and Feedback

PrintPalette is an ongoing project, and I'm always interested in seeing how people are using it.

If you have suggestions, improvements, or have created something that works well with PrintPalette, feel free to get in touch or open an issue in this repository.

## Acknowledgements

A big thank you to my friend Richard for helping me develop the original PrintPalette script. I knew what I wanted the project to do, but needed a hand bringing the idea to life.

## Licence

PrintPalette is released under the [GNU General Public License v3.0](LICENSE).
