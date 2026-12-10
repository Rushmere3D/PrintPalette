# Slicer Setup

PrintPalette can automatically update your WLED LEDs whenever you slice a model.

It does this using a Python post-processing script. The script reads the filament colour information from the generated G-code and sends those colours to your WLED device.

The same updated script supports both **OrcaSlicer and Bambu Studio**.

## 1. Requirements

Before continuing, make sure you have:

- A working WLED setup. See the [WLED Setup Guide](WLED_Setup.md).
- Python installed on your computer.
- The PrintPalette slicer script.
- Your WLED device's IP address.

You can download Python from [Python.org](https://www.python.org/downloads/).

During installation on Windows, make sure Python is added to your PATH if you want to run it from a terminal. You can also use the full path to `python.exe` in your slicer settings.

## 2. Download the PrintPalette script

Download the latest `printpalette_slicer.py` from the repository's [Slicer folder](https://github.com/Rushmere3D/PrintPalette/tree/main/Slicer).

Save it somewhere convenient on your computer.

For example:

`C:\PrintPalette\printpalette_slicer.py`

I recommend keeping it in a dedicated folder rather than your Downloads folder, so it is less likely to be moved or deleted accidentally.

## 3. Configure your WLED IP address

The script needs to know which WLED device to control.

There are two ways to configure this:

**Default IP address**

Open the Python script in a text editor and locate the WLED IP address setting.

Change it to the IP address of your WLED device.

<img width="774" height="50" alt="IP_Address" src="https://github.com/user-attachments/assets/27eacf77-a08f-4b8e-9f11-be6585c03022" />

**Environment variable**

The script also supports the `WLED_IP_ADDRESS` environment variable. This is useful if you use the same script with multiple printers or the watcher application.

If no environment variable is supplied, the script uses its configured default IP address.

Save the script after making any changes.

## 4. OrcaSlicer setup

Open OrcaSlicer and navigate to:

**Printer Settings → Others → Post-processing Scripts**

Add the Python executable and the PrintPalette script path to the post-processing field.

<img width="479" height="374" alt="Orca_PP" src="https://github.com/user-attachments/assets/bf125251-c450-426e-8da6-a4dbe42d20c8" />

For example:

`"C:\Python314\python.exe" "C:\PrintPalette\printpalette_slicer.py";`

Replace these paths with the actual locations on your computer.

The semicolon at the end is used in the OrcaSlicer post-processing field.

Save your printer profile.

When you slice a model, OrcaSlicer will run PrintPalette as part of the slicing process.

## 5. Bambu Studio setup

Bambu Studio also supports post-processing scripts.

Open your printer settings and locate the post-processing scripts field.

Add the Python executable and PrintPalette script paths.

For example:

`"C:\Python314\python.exe" "C:\PrintPalette\printpalette_slicer.py"`

Replace the paths with the actual locations on your computer.

The updated PrintPalette script supports Bambu Studio's G-code filename argument, so it does not rely solely on the environment variable used by OrcaSlicer.

**Windows path tip:** If you copy and paste paths into Bambu Studio, check that there are no invisible characters before the drive letter. If the script fails with error code 2, check that Python and the script paths are correct.

Save your printer profile.

## 6. Configure your filament colours

PrintPalette reads the colour information stored in the sliced G-code.

Make sure your slicer has the correct filament colours assigned before slicing.

The order of the colours matters: the first colour is sent to segment T0, the second to T1, and so on.

<img width="479" height="127" alt="Orca_Filaments" src="https://github.com/user-attachments/assets/ff50fb4f-d4f5-4179-8185-13add2815d6a" />

Your WLED segment order must match the order expected by your printer's tool or filament positions.

For best results, configure the same number of filament positions in your slicer as you have LED segments.

## 7. Test PrintPalette

Once everything is configured:

1. Make sure your WLED device is powered on and accessible.
2. Open a multi-colour project in your slicer.
3. Assign the filament colours you want to use.
4. Slice the model.
5. Watch your WLED LEDs update when slicing completes.

The script clears the previous LED colours before sending the new ones.

If you change filament colours or assignments, slice the model again to update the LEDs.

**Important:** PrintPalette updates the LEDs during slicing. It does not automatically update them when you change a filament assignment without re-slicing.

## Troubleshooting

**The script does not run**

- Check that the Python executable path is correct.
- Check that the PrintPalette script path is correct.
- Make sure both paths are enclosed in quotation marks.
- Check for accidental spaces or invisible characters in the paths.

**The script runs but the LEDs do not change**

- Check that your WLED device is powered on.
- Check that the WLED IP address is correct.
- Make sure your computer and WLED device are on the same network.
- Check that preset ID 1 has been created.

**The wrong colours appear on the LEDs**

- Check the order of the filament colours in your slicer.
- Check that your WLED segments are configured in the same order.
- Make sure you have the correct number of filament positions configured.

## Results

So with all this done and assuming you have the LEDs connected to your WLED device and it is powered up, slicing a file will result in the "filament" colours being sent to the WLED device and displayed on the LED stip.

https://github.com/user-attachments/assets/7696560f-d18c-44b6-b875-31b5234a0a1f


Changing a colour or other parameter in Orca resuting in needing to slicer again and will clear the LEDs and send the new colours.

# Acknowledgments

Big thanks to my friend Richard for his help with the first PrintPalette script, Although I knew what and how I wanted it to work I didn't know how to put this all together. Thanks

## Done!

You should now have PrintPalette updating your WLED LEDs automatically whenever you slice a model.

If you prefer to select an existing G-code file manually, take a look at the [Windows App Setup](App_Setup.md).
