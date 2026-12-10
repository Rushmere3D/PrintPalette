# Multi-printer G-code Watcher Setup

The PrintPalette watcher is an optional tool for automatically updating multiple WLED devices.

It monitors selected folders for new G-code files. When a new file is detected, the watcher runs the PrintPalette script and sends the filament colours to the WLED device assigned to that folder.

This is particularly useful if you have multiple printers, each with its own WLED LED indicator.

For example:

| Printer | Watched folder | WLED IP |
|---|---|---|
| Printer 1 | `D:\Printer1Gcode` | `192.168.1.100` |
| Printer 2 | `D:\Printer2Gcode` | `192.168.1.101` |
| Printer 3 | `D:\Printer3Gcode` | `192.168.1.102` |

The watcher is designed for Windows.

## 1. Requirements

You will need:

- Python installed on your Windows computer.
- The PrintPalette slicer script.
- The watcher script from the repository.
- A WLED device configured for each printer.
- A folder where each printer's G-code files are saved.

Complete the [WLED Setup Guide](WLED_Setup.md) for each WLED device before continuing.

## 2. Install the Python packages

Open PowerShell or Command Prompt.

Install the `watchdog` package:

```powershell
pip install watchdog
```

This package allows the watcher to monitor folders for new files.

If you want to package the watcher as a standalone Windows executable, also install PyInstaller:

```powershell
pip install pyinstaller
```

## 3. Download the watcher script

Download `watcher_multi.py` from the repository's [Watcher Script folder](https://github.com/Rushmere3D/PrintPalette/tree/main/Watcher%20Script).

Save it somewhere convenient.

For example:

`C:\PrintPalette\watcher_multi.py`

## 4. Configure the watched folders and WLED IP addresses

Open `watcher_multi.py` in a text editor.

Locate the `WATCH_CONFIG` section:

```python
WATCH_CONFIG = {
    r"D:\VoronGcode": "192.168.1.221",
    r"D:\ToolchangerGcode": "192.168.1.204",
    r"D:\TestGcode": "192.168.1.215",
}
```

Each entry contains two pieces of information:

- The folder to monitor.
- The IP address of the WLED device associated with that printer.

Replace the example paths and IP addresses with your own.

For example:

```python
WATCH_CONFIG = {
    r"C:\GCode\Printer1": "192.168.1.100",
    r"C:\GCode\Printer2": "192.168.1.101",
}
```

Make sure each folder already exists and that your slicer saves G-code into the matching folder.

## 5. Configure the PrintPalette script path

Next, locate the `LED_SCRIPT` setting:

```python
LED_SCRIPT = r"C:\PrintPalette\printpalette_slicer.py"
```

Change this to the full path of your PrintPalette slicer script.

The script must support the `SLIC3R_PP_OUTPUT_NAME` and `WLED_IP_ADDRESS` environment variables so that the watcher can pass the G-code filename and the correct WLED address.

Save your changes.

## 6. Test the watcher

Open PowerShell or Command Prompt.

Run the watcher:

```powershell
python "C:\PrintPalette\watcher_multi.py"
```

You should see a message for each folder being monitored.

For example:

```text
Watching folder: C:\GCode\Printer1
Watching folder: C:\GCode\Printer2
```

Now save a new G-code file into one of the watched folders.

The watcher should detect the new file, identify which printer folder it belongs to and run PrintPalette using that printer's WLED IP address.

Keep the terminal window open while testing.

To stop the watcher, press `Ctrl+C`.

## 7. Create a standalone Windows executable (optional)

If you don't want to run the watcher through Python every time, you can package it as a Windows executable using PyInstaller.

Open PowerShell or Command Prompt and navigate to the folder containing `watcher_multi.py`.

For example:

```powershell
cd C:\PrintPalette
```

Run:

```powershell
pyinstaller --onefile --console watcher_multi.py
```

When the process finishes, the executable will be created in the `dist` folder.

You should find:

`dist\watcher_multi.exe`

I recommend keeping the console enabled while testing so you can see which folders are being monitored and whether new files are detected.

Once you're happy with the setup, you can build a background version without a console using:

```powershell
pyinstaller --onefile --noconsole watcher_multi.py
```

## 8. Start the watcher automatically with Windows (optional)

You can configure Windows to start the watcher whenever you sign in.

1. Press `Win + R`.
2. Enter:

   ```text
   shell:startup
   ```

3. Press Enter.
4. Copy your `watcher_multi.exe` into the Startup folder.

The watcher will now start automatically when you sign in to Windows.

## Important notes

- The watcher monitors the configured folders, not the slicer itself.
- Your slicer must save G-code into one of the monitored folders.
- Each watched folder should have its own WLED IP address.
- The watcher currently monitors the folders without searching subfolders.
- The watcher reacts to newly created `.gcode` files. Moving or copying a file into a watched folder may also trigger it.
- Keep the watcher running while you want automatic updates.

## Done!

You now have one computer monitoring multiple printer G-code folders and automatically updating the correct PrintPalette WLED device when new files appear.
