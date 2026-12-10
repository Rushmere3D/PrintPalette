import os
import re
import subprocess
import sys
import time

# User-configurable default. This can also be overridden by WLED_IP_ADDRESS.
wled_ip_address = os.getenv("WLED_IP_ADDRESS", "192.168.1.215")

CREATE_NO_WINDOW = 0x08000000  # Windows-specific flag to hide CMD windows


def send_curl_to_wled(ss_value, color):
    """Send one colour to the corresponding WLED segment."""
    curl_command = (
        f'curl "http://{wled_ip_address}/win&T=1&A=64&FX=0&SX=0'
        f'&SS={ss_value}&CL=H{color}"'
    )
    subprocess.run(
        curl_command,
        shell=True,
        creationflags=CREATE_NO_WINDOW
    )


def clear_leds_with_preset():
    """Clear/reset the LEDs using the configured WLED preset."""
    curl_command = f'curl "http://{wled_ip_address}/win&PL=1"'
    subprocess.run(
        curl_command,
        shell=True,
        creationflags=CREATE_NO_WINDOW
    )


def get_gcode_path():
    """
    Find the G-code path supplied by the slicer.

    OrcaSlicer/PrusaSlicer-compatible environment variable is checked first.
    Bambu Studio can supply the output path as the first command-line argument.
    """
    env_path = os.getenv("SLIC3R_PP_OUTPUT_NAME")
    if env_path:
        return env_path

    # Bambu Studio post-processing invocation: script receives the G-code path.
    if len(sys.argv) > 1 and sys.argv[1].strip():
        return sys.argv[1].strip().strip('"')

    return None


def extract_colours(gcode_path):
    """
    Read filament colours from G-code metadata.

    Prefer filament_colour, which contains the individual filament colours.
    Fall back to extruder_colour for existing OrcaSlicer workflows.
    """
    filament_colours = None
    extruder_colours = None

    with open(gcode_path, "r", encoding="utf-8-sig", errors="replace") as gcode_file:
        for line in gcode_file:
            if line.startswith("; filament_colour ="):
                values = re.findall(r"#([0-9A-Fa-f]{6})", line)
                if values:
                    filament_colours = values
                    break

            if line.startswith("; extruder_colour ="):
                values = re.findall(r"#([0-9A-Fa-f]{6})", line)
                if values and extruder_colours is None:
                    extruder_colours = values

    return filament_colours if filament_colours else extruder_colours


def main():
    gcode_path = get_gcode_path()

    if not gcode_path:
        print(
            "No G-code path supplied. Expected SLIC3R_PP_OUTPUT_NAME "
            "or the G-code path as the first command-line argument."
        )
        return 1

    if not os.path.isfile(gcode_path):
        print(f"G-code file not found: {gcode_path}")
        return 1

    try:
        colours = extract_colours(gcode_path)
    except OSError as error:
        print(f"Could not read G-code file: {error}")
        return 1

    if not colours:
        print(
            "No filament_colour or extruder_colour metadata found "
            f"in: {gcode_path}"
        )
        return 1

    print(f"Using WLED device at {wled_ip_address}")
    print(f"Found {len(colours)} colour(s): {', '.join('#' + c for c in colours)}")

    clear_leds_with_preset()
    time.sleep(0.1)

    for index, colour in enumerate(colours):
        send_curl_to_wled(index, colour.upper())
        time.sleep(0.1)

    print("PrintPalette colours sent to WLED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
