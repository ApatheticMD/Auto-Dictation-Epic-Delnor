print(f"SETUP: Importing sys.")
import sys
print(f"SETUP: Importing os.")
import os
print(f"SETUP: Importing ctypes.")
from ctypes import windll

print(f"SETUP: Importing top_level_gui.")
from gui import top_level_gui

print(f"SETUP: Establishing windows.")
windll.user32.ShowWindow(windll.kernel32.GetConsoleWindow(), 1)

print(f"SETUP: Setup complete.")

def resource_path(relative_path):
    """
    Takes in the relative_path of the file, and converts if needed to allow compiling.
    Should use whenever importing or reading a file stored in a directory.
    Try to change to _MEIPASS2 if having import errors.
    Args:
        relative_path (string): Relative path to file of interest.

    Returns:
        String: Correct path for use raw vs compiled.
    """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

def main():
    gui = top_level_gui.TopLevelGUI()

"""     from functions import epic_control
    ec = epic_control.EpicControlNative()

    print(f"TESTING: status of get_specimens = {ec.get_specimens()}")
    print(f"TESTING: status of process_specimens = {ec.process_specimens()}")
    print(f"TESTING: safe_automation results: {ec.run_safe_automation()}")

    try:
        from tests import epic_uia_sniffer
        import time
        ec.click_specimen_coords()
        time.sleep(1)
        epic_uia_sniffer.main()
    except Exception as e:
        print(f"ERROR: Unable to save UIA elements. Error: {e}")
    
    
    gui = top_level_gui.TopLevelGUI() """

if __name__ == "__main__":
    main()