# WLED Setup

Before using PrintPalette, you need a WLED device connected to an addressable RGB LED strip or PCB.

PrintPalette communicates with WLED over your local network, using WLED's HTTP interface to control the LED segments.

This guide will walk you through installing WLED, configuring your LEDs, creating the required segments and saving the default preset.

## 1. What you'll need

- An ESP8266 or ESP32-compatible device.
- Addressable RGB LEDs.
- A suitable power supply for your LEDs.
- Your device connected to your local network.

A popular low-cost option is the [WeMos D1 Mini](https://s.click.aliexpress.com/e/_oBwEcnE).

**Important:** Make sure your power supply is suitable for the number and type of LEDs you are using. Do not assume the USB supply powering your controller can also safely power a larger LED strip.

## 2. Install WLED

The easiest way to install WLED is through the official web installer.

1. Connect your ESP device to your computer.
2. Visit the [official WLED installation guide](https://kno.wled.ge/basics/install-binary/).
3. Follow the instructions for the web installer.
4. Once installation is complete, connect the device to your Wi-Fi network.
5. Find the IP address assigned to your WLED device.

You should now be able to open the WLED interface by entering its IP address into a web browser.

For example:

`http://192.168.1.100`

Once you’ve completed this you’ll be able to connect to the device running WLED though the Web UI and be presented with this screen.

<img width="1920" height="923" alt="Home" src="https://github.com/user-attachments/assets/a9e6ffe8-3a83-4edd-a270-6c8fe1cae005" />

## 3. Configure your LED count

Open WLED and navigate to:

**Config → LED Preferences**

Set the LED count to the total number of physical LEDs connected to your controller.

For example, my setup uses eight LEDs to represent four tools, giving each tool two LEDs.

The LED count does not need to match the number of tools. You can use as many LEDs per tool as you like.

Save your settings before continuing.

<img width="389" height="467" alt="LED_Length" src="https://github.com/user-attachments/assets/fc928c1f-5409-4612-85c2-cddbbd8ea47b" />

## 4. Configure your LED segments

PrintPalette uses WLED's [Segments](https://kno.wled.ge/features/segments/) feature.

Each segment represents one tool, extruder, lane or filament position on your printer.

For example, if you have four tools and eight LEDs, you could configure the segments as follows:

| Segment | Start LED | End LED |
|---|---:|---:|
| T0 | 0 | 2 |
| T1 | 2 | 4 |
| T2 | 4 | 6 |
| T3 | 6 | 8 |

**Note:** WLED uses zero-based LED numbering. The end position is exclusive, so the first segment above covers LEDs 0 and 1.

To create your segments:

1. Return to the WLED main interface.
2. Create or select a segment.
3. Give it a recognisable name, such as T0, T1, T2 and so on.
4. Set its start and stop LED positions.
5. Save the segment using the tick icon.
6. Repeat for each tool or filament position.

Once the first segment is configured, WLED provides an option to automatically create additional segments. This can save time when setting up a longer LED strip.

Make sure the segment order matches the order of your printer's tools or filament positions.

<img width="331" height="364" alt="Seg_0" src="https://github.com/user-attachments/assets/e7fd227c-9425-4be7-a9fc-e5605537ba79" /> <img width="318" height="324" alt="Seg_1" src="https://github.com/user-attachments/assets/1e089dbd-6081-4836-8c7c-ca582d5772df" /> <img width="326" height="328" alt="Seg_2" src="https://github.com/user-attachments/assets/da1266c4-c009-4943-a563-72ec93bcb296" /> <img width="329" height="327" alt="Seg_3" src="https://github.com/user-attachments/assets/ca574d57-4ee0-4d5a-90a9-a55cc70e5039" />

## 5. Create the default OFF preset

PrintPalette uses WLED preset ID **1** to clear the LEDs before sending new colours.

This is an important part of the setup.

1. Select each LED segment.
2. Set the segment colour to black/off.
3. Repeat until all segments are switched off.
4. Open the Presets menu.
5. Create a new preset named something like `OFF`, `RESET` or `CLEAR`.
6. Enable **Use current state**.
7. Enable **Save segment bounds**.
8. Enable **Apply at boot** if you want the LEDs to start off when WLED restarts.
9. Set **Save to ID** to `1`.
10. Save the preset.

The preset must be saved as ID 1 because that is the preset PrintPalette uses when clearing the LEDs.

<img width="311" height="397" alt="Preset" src="https://github.com/user-attachments/assets/af422d3f-d5c9-45b1-bf91-9366ba54e307" />

## 6. Check your setup

Before moving on, check that:

- WLED is accessible from your computer.
- The LED count is correct.
- You have one segment for each tool or filament position.
- Your segments are in the correct order.
- Preset ID 1 switches all the LEDs off.

That's WLED ready!

You can now move on to the [Slicer Setup](Slicer_Setup.md), [Windows App Setup](App_Setup.md) or [Watcher Setup](WatcherScript.md).
