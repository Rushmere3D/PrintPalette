import ipaddress
import os
import re
import sys
import tkinter as tk
import time
import json
import zipfile
from tkinter import filedialog, messagebox, ttk
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

APP_TITLE = "PrintPalette"
DEFAULT_WLED_IP = "192.168.1.100"
WLED_TIMEOUT = 5
WLED_COMMAND_DELAY = 0.2  # Allow WLED time to apply each update.
CLEAR_PRESET_ID = 1

LIGHT_THEME = {
    "bg": "#f0f0f0", "fg": "#000000",
    "entry_bg": "#ffffff", "btn_bg": "#e0e0e0", "btn_fg": "#000000"
}
DARK_THEME = {
    "bg": "#1e1e1e", "fg": "#ffffff",
    "entry_bg": "#2e2e2e", "btn_bg": "#444444", "btn_fg": "#ffffff"
}

# Keep config.txt beside the .py file or packaged executable, not the
# current working directory (which can vary depending on how it is launched).
APP_DIR = os.path.dirname(
    sys.executable if getattr(sys, "frozen", False)
    else os.path.abspath(__file__)
)
CONFIG_FILE = os.path.join(APP_DIR, "config.txt")


def load_config():
    ip, theme = DEFAULT_WLED_IP, "light"
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as config:
            for line in config:
                key, sep, value = line.strip().partition("=")
                if sep and key.lower() == "ip":
                    ip = value.strip() or DEFAULT_WLED_IP
                elif sep and key.lower() == "theme":
                    theme = value.strip().lower()
    except FileNotFoundError:
        pass
    except OSError as exc:
        print(f"Could not read config: {exc}")
    return ip, theme


def save_config(ip, theme):
    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as config:
            config.write(f"ip={ip}\ntheme={theme}\n")
    except OSError as exc:
        messagebox.showerror("Configuration Error", f"Could not save:\n{CONFIG_FILE}\n\n{exc}")


def _colours_from_metadata_text(text):
    """Return valid six-digit hex colours found in a metadata value."""
    return [f"#{value.upper()}" for value in re.findall(
        r"#([A-Fa-f0-9]{6})", str(text)
    )]


def _find_colour_metadata(data):
    """
    Recursively find filament_colour / extruder_colour values in slicer
    project settings. Return the first non-empty value for each key.
    """
    found = {"filament_colour": None, "extruder_colour": None}

    def walk(item):
        if isinstance(item, dict):
            for key, value in item.items():
                normalised_key = str(key).lower()
                if normalised_key in found and found[normalised_key] is None:
                    # Values may be arrays, strings, or JSON-encoded arrays.
                    candidate = value
                    if isinstance(candidate, str):
                        try:
                            candidate = json.loads(candidate)
                        except (json.JSONDecodeError, TypeError):
                            pass
                    colours = _colours_from_metadata_text(candidate)
                    if colours:
                        found[normalised_key] = colours
                walk(value)
        elif isinstance(item, list):
            for value in item:
                walk(value)

    walk(data)
    return found


def _extract_colours_from_gcode_stream(stream):
    """Extract colour comments from an already-open text G-code stream."""
    found = {"filament_colour": None, "extruder_colour": None}

    for line in stream:
        lower = line.lower()
        for key in found:
            if found[key] is None and key in lower:
                position = lower.index(key) + len(key)
                colours = _colours_from_metadata_text(line[position:])
                if colours:
                    found[key] = colours

    if found["filament_colour"]:
        return found["filament_colour"], "filament_colour"
    if found["extruder_colour"]:
        return found["extruder_colour"], "extruder_colour"
    return [], None


def extract_gcode_colours(filepath):
    """
    Read colours from G-code or a slicer 3MF project.

    For 3MF, inspect project_settings.config first (used by Bambu Studio
    and OrcaSlicer), then fall back to any G-code stored inside the archive.
    """
    extension = os.path.splitext(filepath)[1].lower()

    if extension == ".gcode":
        with open(filepath, "r", encoding="utf-8-sig", errors="replace") as gcode:
            return _extract_colours_from_gcode_stream(gcode)

    if extension != ".3mf":
        raise ValueError("Please select a .gcode or .3mf file.")

    try:
        with zipfile.ZipFile(filepath, "r") as archive:
            # Slicer project settings normally hold the filament colour list.
            config_names = [
                name for name in archive.namelist()
                if name.lower().endswith("project_settings.config")
                or name.lower().endswith("slice_info.config")
            ]

            metadata_colours = {
                "filament_colour": None,
                "extruder_colour": None,
            }

            for name in config_names:
                try:
                    raw = archive.read(name).decode("utf-8-sig", errors="replace")
                    settings = json.loads(raw)
                    current = _find_colour_metadata(settings)
                    for key in metadata_colours:
                        if metadata_colours[key] is None and current[key]:
                            metadata_colours[key] = current[key]
                except (json.JSONDecodeError, UnicodeDecodeError):
                    # Some auxiliary config files are not JSON; skip them.
                    continue

            if metadata_colours["filament_colour"]:
                return metadata_colours["filament_colour"], "filament_colour"
            if metadata_colours["extruder_colour"]:
                return metadata_colours["extruder_colour"], "extruder_colour"

            # Some 3MF variants contain sliced G-code. Use it if settings
            # metadata did not provide colours.
            gcode_names = [
                name for name in archive.namelist()
                if name.lower().endswith(".gcode")
            ]
            for name in gcode_names:
                with archive.open(name, "r") as binary_gcode:
                    import io
                    text_stream = io.TextIOWrapper(
                        binary_gcode, encoding="utf-8-sig", errors="replace"
                    )
                    colours, source = _extract_colours_from_gcode_stream(text_stream)
                    if colours:
                        return colours, source

    except zipfile.BadZipFile as exc:
        raise ValueError("The selected .3mf file is not a valid 3MF archive.") from exc

    return [], None


def wled_request(wled_ip, command):
    url = f"http://{wled_ip}/{command}"
    print(f"Sending: {url}")
    try:
        with urlopen(url, timeout=WLED_TIMEOUT) as response:
            response.read()
            if response.status >= 400:
                raise RuntimeError(f"WLED returned HTTP {response.status}.")
    except HTTPError as exc:
        raise RuntimeError(f"WLED returned HTTP error {exc.code}.") from exc
    except URLError as exc:
        raise RuntimeError(f"Could not contact WLED at {wled_ip}: {exc.reason}") from exc
    except TimeoutError as exc:
        raise RuntimeError(f"WLED at {wled_ip} did not respond within {WLED_TIMEOUT}s.") from exc


def clear_wled_slots(wled_ip):
    wled_request(wled_ip, f"win&PL={CLEAR_PRESET_ID}")


def send_color_to_wled(hex_color, wled_ip, segment_index):
    colour = hex_color.lstrip("#").upper()
    if not re.fullmatch(r"[0-9A-F]{6}", colour):
        raise ValueError(f"Invalid colour: {hex_color}")
    wled_request(
        wled_ip,
        f"win&T=1&A=64&FX=0&SX=0&SS={segment_index}&CL=H{colour}",
    )


class PrintPaletteApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("600x370")
        self.root.minsize(500, 330)

        saved_ip, saved_theme = load_config()
        self.theme = DARK_THEME if saved_theme == "dark" else LIGHT_THEME
        self.build_ui(saved_ip)
        self.apply_theme()
        self.update_theme_icon()

    def build_ui(self, saved_ip):
        self.top_frame = tk.Frame(self.root)
        self.top_frame.pack(fill="x", pady=(5, 0), padx=5)

        self.theme_button = tk.Button(
            self.top_frame, text="", command=self.toggle_theme, bd=0,
            font=("Arial", 14)
        )
        self.theme_button.pack(side="right", padx=5)

        tk.Label(self.root, text="WLED IP Address:").pack(pady=(10, 0))
        self.ip_entry = tk.Entry(self.root, width=30)
        self.ip_entry.insert(0, saved_ip)
        self.ip_entry.pack(pady=5)

        self.clear_button = tk.Button(
            self.root, text="Clear LED Slots", command=self.manual_clear_leds
        )
        self.clear_button.pack(pady=12)

        self.select_button = tk.Button(
            self.root, text="Select GCode File", command=self.open_gcode_file
        )
        self.select_button.pack(pady=12)

        tk.Label(self.root, text="Colours Sent:").pack(pady=(8, 0))
        self.color_frame = tk.Frame(self.root)
        self.color_frame.pack(pady=8)

        self.progress = ttk.Progressbar(
            self.root, length=300, mode="determinate", maximum=100
        )
        self.progress.pack(pady=5)
        self.status_label = tk.Label(self.root, text="Ready")
        self.status_label.pack(pady=3)

    def apply_theme(self):
        theme = self.theme
        self.root.configure(bg=theme["bg"])
        self._apply_to_children(self.root, theme)

    def _apply_to_children(self, parent, theme):
        for widget in parent.winfo_children():
            try:
                if isinstance(widget, tk.Frame):
                    widget.configure(bg=theme["bg"])
                elif isinstance(widget, tk.Label):
                    widget.configure(bg=theme["bg"], fg=theme["fg"])
                elif isinstance(widget, tk.Entry):
                    widget.configure(
                        bg=theme["entry_bg"], fg=theme["fg"],
                        insertbackground=theme["fg"]
                    )
                elif isinstance(widget, tk.Button):
                    widget.configure(bg=theme["btn_bg"], fg=theme["btn_fg"])
            except tk.TclError:
                pass
            self._apply_to_children(widget, theme)

    def update_theme_icon(self):
        self.theme_button.config(text="🌞" if self.theme == DARK_THEME else "🌙")

    def save_settings(self):
        save_config(
            self.ip_entry.get().strip(),
            "dark" if self.theme == DARK_THEME else "light",
        )

    def toggle_theme(self):
        self.theme = LIGHT_THEME if self.theme == DARK_THEME else DARK_THEME
        self.apply_theme()
        self.update_theme_icon()
        self.save_settings()

    def get_wled_ip(self):
        value = self.ip_entry.get().strip()
        try:
            ipaddress.ip_address(value)
            return value
        except ValueError:
            messagebox.showerror(
                "Invalid IP Address", "Please enter a valid WLED IP address.",
                parent=self.root
            )
            return None

    def display_colours(self, colours):
        for widget in self.color_frame.winfo_children():
            widget.destroy()
        for colour in colours:
            tk.Label(
                self.color_frame, bg=colour, width=4, height=2,
                relief="ridge", bd=1
            ).pack(side=tk.LEFT, padx=3)

    def manual_clear_leds(self):
        wled_ip = self.get_wled_ip()
        if not wled_ip:
            return
        self.status_label.config(text="Clearing LED slots...")
        self.root.update_idletasks()
        try:
            clear_wled_slots(wled_ip)
            self.display_colours([])
            self.status_label.config(text="LED slots cleared")
            messagebox.showinfo("Done", "Cleared LED slots.", parent=self.root)
            self.save_settings()
        except Exception as exc:
            self.status_label.config(text="WLED request failed")
            messagebox.showerror("WLED Error", str(exc), parent=self.root)

    def open_gcode_file(self):
        wled_ip = self.get_wled_ip()
        if not wled_ip:
            return

        filepath = filedialog.askopenfilename(
            parent=self.root, title="Select G-code file",
            filetypes=[("G-code and 3MF Files", ("*.gcode", "*.3mf")), ("G-code Files", "*.gcode"), ("3MF Project Files", "*.3mf"), ("All Files", "*.*")]
        )
        if not filepath:
            return

        self.save_settings()
        self.status_label.config(text="Reading G-code...")
        self.progress["value"] = 0
        self.root.update_idletasks()

        try:
            colours, source = extract_gcode_colours(filepath)
            if not colours:
                self.status_label.config(text="No colours found")
                messagebox.showwarning(
                    "No Colours Found",
                    "No colours were found in the selected file. For 3MF files, "
                    "the project must contain slicer colour settings or embedded G-code.",
                    parent=self.root
                )
                return

            self.status_label.config(text="Clearing LED slots...")
            self.root.update_idletasks()
            clear_wled_slots(wled_ip)
            time.sleep(WLED_COMMAND_DELAY)

            total = len(colours)
            for index, colour in enumerate(colours):
                self.status_label.config(text=f"Sending colour {index + 1} of {total}...")
                self.root.update_idletasks()
                send_color_to_wled(colour, wled_ip, index)
                # Space out legacy /win requests so WLED can apply each segment update.
                if index < total - 1:
                    time.sleep(WLED_COMMAND_DELAY)
                self.progress["value"] = (index + 1) * 100 / total
                self.root.update_idletasks()

            self.display_colours(colours)
            self.status_label.config(text=f"Done — sent {total} colours")
            messagebox.showinfo(
                "Done", f"Sent {total} colours to WLED.\nSource: {source}",
                parent=self.root
            )
        except (OSError, RuntimeError, ValueError) as exc:
            self.status_label.config(text="Error")
            messagebox.showerror("PrintPalette Error", str(exc), parent=self.root)
        finally:
            self.progress["value"] = 0


def main():
    root = tk.Tk()
    PrintPaletteApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
