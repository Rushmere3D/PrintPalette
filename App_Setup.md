# PrintPalette Windows App Setup

The PrintPalette Windows application provides an alternative to using the slicer post-processing script.

It is useful if:

- You don't want to run a post-processing script in your slicer.
- You use a slicer that isn't currently supported by the post-processing script.
- You already have a sliced G-code file and don't want to slice it again.

The application lets you select a G-code file, extract its filament colours and send them to your WLED device.

## 1. Requirements

Before using the application, make sure you have completed the [WLED Setup Guide](WLED_Setup.md).

You will also need:

- A Windows computer.
- A working WLED device on your local network.
- A sliced G-code file containing filament colour information.

**You do not need to install Python to use the packaged Windows application.**

## 2. Download the application

Open the repository's [App folder](https://github.com/Rushmere3D/PrintPalette/tree/main/App).

Download these two files:

- `printpalette_app.exe`
- `config.txt`

Save both files into the same folder on your computer.

For example:

`C:\PrintPalette\`

Keep the two files together so the application can save and load its configuration.

## 3. Start the application

Double-click `printpalette_app.exe` to launch PrintPalette.

The application window includes:

- WLED IP Address
- Clear LED Slots
- Select GCode File
- Colours Sent
- A progress bar and status message
- A theme toggle for light and dark mode

## 4. Configure your WLED device

Enter the IP address of your WLED device into the IP address field.

For example:

`192.168.1.100`

This is the same address you use to access the WLED web interface.

The application remembers your IP address and theme selection in `config.txt`, so you shouldn't need to enter them every time.

## 5. Select a .gcode or .3mf file

Click **Select .gcode  or .3mf  File**.

A file browser will open, allowing you to select a previously sliced `.gcode  or .3mf` file.

Once you select the file, PrintPalette will:

1. Read the G-code file.
2. Extract the filament colour information.
3. Clear the existing LED colours using WLED preset ID 1.
4. Send the new colours to the corresponding LED segments.
5. Display the colours sent in the application.

A confirmation message will appear when the process is complete.

## 6. Clear the LED slots

The **Clear LED Slots** button provides a manual way to switch off your LED segments.

This is useful when you have finished with a print or want to clear the previous colour assignment.

The application uses the same WLED preset ID 1 configured in the [WLED Setup Guide](WLED_Setup.md).

## 7. Changing the application theme

You can switch between light and dark themes using the icon in the top-right corner of the application.

Your selection is saved in `config.txt` and will be remembered next time you launch PrintPalette.

## Troubleshooting

**The application cannot connect to WLED**

- Check that the WLED device is powered on.
- Check that the IP address is correct.
- Make sure your computer and WLED device are connected to the same network.

**No colours are found**

- Make sure you selected a sliced `.gcode` file.
- Check that the file contains filament colour metadata.
- Try a different multi-colour G-code file.

**The LEDs do not clear**

- Check that you created the default OFF preset in WLED.
- Make sure the preset was saved as ID 1.

**The application does not remember my settings**

- Make sure `config.txt` is in the same folder as `printpalette_app.exe`.
- Check that the folder allows the application to write to the configuration file.

## That's it!

You can now use PrintPalette to update your LED colours from any compatible G-code file without needing to re-slice your model.
