import sys
import os
print(f"SETUP: Importing inspect.")
import inspect
print(f"SETUP: Importing time.")
import time
print(f"SETUP: Importing threading.")
import threading
import pyautogui
print(f"SETUP: Importing regex.")
import re
import string
print(f"SETUP: Importing pyperclip.")
import pyperclip
import ctypes
print(f"SETUP: Importing pynput.")
import pynput
import keyboard

currentdir = os.path.dirname(os.path.abspath(inspect.getfile(inspect.currentframe())))
parentdir = os.path.dirname(currentdir)
sys.path.insert(0, parentdir)

print(f"SETUP: Importing pywinauto.")
from pywinauto import Application, findwindows

print(f"SETUP: Importing computer_control.")
from functions import computer_control

epic_window_name = r"Foundation Production"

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

class EpicControlNative:
    def __init__(self):
        self.computer_control = computer_control
        self._pause_event = threading.Event()
        self._pause_event.set()
        self.app = None
        self.main_window = None
        self._cached_hwnd = None
        self.raw_clipboard = None
        self.specimens_image = resource_path("functions/images/specimens_image.png")
        self.connect_to_epic()

    def connect_to_epic(self):
        """
        Connects directly to Epic's backend UI tree using UIA. Some limitations due to administrator restrictions.
        """
        try:
            self._cached_hwnd = findwindows.find_window(title_re=epic_window_name)
            self.app = Application(backend="uia").connect(handle=self._cached_hwnd)
            self.main_window = self.app.window(handle=self._cached_hwnd)
        except Exception as e:
            print(f"ERROR: Could not connect to Epic UI Tree: {e}")
            self._cached_hwnd = None

    def epic_handle(self):
        if self._cached_hwnd:
            return self._cached_hwnd
        try:
            self._cached_hwnd = findwindows.find_window(title_re=epic_window_name)
        except:
            self._cached_hwnd = None
        return self._cached_hwnd

    def check_epic_active(self):
        epic_handle = self.epic_handle()
        active_handle = self.computer_control.active_window_handle()
        return epic_handle == active_handle if epic_handle else False

    def reactivate_epic(self):
        hwnd = self.epic_handle()
        if hwnd:
            ctypes.windll.user32.ShowWindow(hwnd, 3)
            ctypes.windll.user32.SetForegroundWindow(hwnd)

    def monitor_window(self, stop_event):
        while not stop_event.is_set():
            if self.check_epic_active():
                self._pause_event.set() 
            else:
                self._pause_event.clear()
                self.reactivate_epic()
                
            time.sleep(0.05)

    def wait_if_paused(self):
        self._pause_event.wait()

    def navigate_to_specimens(self):
        snapshot_tab = self.main_window.child_window(
            title="Snapshot", 
            control_type="TabItem"
        )
        snapshot_tab.wait('visible', timeout=1)
        try:
            snapshot_tab.select()
        except Exception as e:
            print(f"ERROR: Unable to select snapshot tab: {e}")
        
        try:
            summary_btn = self.main_window.child_window(title="Summary", control_type="Button")
            summary_btn.wait('visible', timeout=1)
            print(f"INFO: toggling button: {summary_btn.toggle()}")
        except Exception as e:
            print(f"WARN: Unable to select summary button on first attempt. Trying backup: {e}")
            try:
                summary_btn = self.main_window.child_window(title="Summary", control_type="Button", found_index=0)
                summary_btn.wait('visible', timeout=1)
                print(f"INFO: toggling button: {summary_btn.toggle()}")
            except Exception as e:
                print(f"ERROR: Unable to select summary button on backup: {e}")

        time.sleep(0.05)

    def click_specimens(self):
        try:
            start_clipboard = computer_control.grab_clipboard()
        except:
            start_clipboard = None
            
        if start_clipboard:
            print(f"INFO: Clipboard not empty at start: starting clipboard:\n   ================ \n   {start_clipboard}\n   ================")
            computer_control.empty_clipboard()
            print(f"INFO: Clipboard status after deletion: clipboard:\n   ================ \n   {computer_control.grab_clipboard()}\n   ================")
            
        time.sleep(0.05)
        self.click_specimen_coords()
        self.copy_all_specimens()
        time.sleep(0.05)
        
        raw_clipboard = computer_control.try_all_clipboard_methods()
        time.sleep(0.05)    
        if not raw_clipboard:
            print("ERROR: Ultimate clipboard retrieval failure across all strategies.")
            return False
        
        self.raw_clipboard = raw_clipboard
        if start_clipboard:
            try:
                computer_control.set_clipboard(start_clipboard)
                time.sleep(0.05)
            except:
                print(f"WARN: Unable to set clipboard back to original state: starting clipboard: {start_clipboard}")
        return True
            
    def click_specimen_coords(self):
        specimen_image = self.main_window.child_window(title="Specimens", control_type="Text")
        specimen_image.wait('visible', timeout=1)
        specimen_image.click_input("right")

        try:
            specimen_image.wait('visible', timeout=1)
        except:
            from tests import epic_uia_sniffer
            print(f"ERROR: Timeout waiting for 'specimens' tab to appear.")
            epic_uia_sniffer.main()
        try:
            specimen_image.click_input("right")
        except:
            print(f"ERROR: Unable to click 'specimens' button.")
        
    def copy_all_specimens(self):
        #for _ in range(4):
        #    pyautogui.press('down')
        #time.sleep(0.01)
        #pyautogui.press('enter')
        copy_button = self.main_window.child_window(
            title="Copy All ", 
            class_name="cmBtn imgBtn",
            #control_type="cmBtn"
        )
        try:
            copy_button.wait('visible', timeout=1)
        except:
            from tests import epic_uia_sniffer
            print(f"ERROR: Timeout waiting for 'copy all' button to appear.")
            epic_uia_sniffer.main()
        try:
            copy_button.click_input()
        except:
            print(f"ERROR: Unable to click 'copy all' button.")
          
    def get_specimens(self):
        status = None
        if not self.check_epic_active():
            print(f"INFO: Epic not currently focused, reactivating window.")
            self.reactivate_epic()
            time.sleep(0.01)
        try:
            status = self.click_specimens()
        except:
            try:
                print(f"WARN: Issue right clicking specimens.")
                self.wait_if_paused()
                try:
                    self.navigate_to_specimens()
                except Exception as e:
                    print(f"ERROR: Unable to navigate to specimens: {e}")
                self.wait_if_paused()
                
                try:
                    status = self.click_specimens()
                except Exception as e:
                    print(f"ERROR: Unable to click specimens on backup: {e}")
                
            except Exception as e:
                print(f"ERROR: Execution failed: {e}")
        return status

    def process_specimens(self):
        print("=== PROCESS_SPECIMENS DEBUG ===")
        print(f"self.raw_clipboard exists: {self.raw_clipboard is not None}")

        if self.raw_clipboard:
            print(f"Length: {len(str(self.raw_clipboard))}")
            print(f"First 500 chars:\n{str(self.raw_clipboard)[:500]}")
        else:
            print("self.raw_clipboard is None")
        text = str(self.raw_clipboard) if self.raw_clipboard else ""
        lines = [line.strip() for line in text.splitlines() if line.strip()]

        parts_dict = {}
        
        # Target column index mappings (will be detected dynamically)
        id_idx = 0
        protocol_idx = 1
        desc_idx = None

        for line in lines:
            # --- HARD STOP CRITERIA ---
            if re.match(r'^(Questions|Order Question|Linked Orders|Other Orders)', line, re.IGNORECASE):
                break

            # Normalize spaces/tabs into clean list elements
            normalized = re.sub(r'(?:\t|\s{2,})', '|', line)
            parts = [p.strip() for p in normalized.split('|') if p.strip()]
            if not parts:
                continue

            # --- DYNAMIC HEADER DETECTION ---
            # If the line contains layout header names, dynamically find where 'Description' lives
            if "ID" in parts and "Protocol" in parts:
                lower_parts = [p.lower() for p in parts]
                if "description" in lower_parts:
                    desc_idx = lower_parts.index("description")
                    id_idx = lower_parts.index("id")
                    protocol_idx = lower_parts.index("protocol")
                continue

            # --- PROCESS ROWS ---
            # Look for a valid row starting with a isolated ID letter (A-Z)
            
            first_field = re.sub(
                r'\s+Primary Specimen$',
                '',
                parts[0],
                flags=re.IGNORECASE
            )
            print(f"LINE: {repr(line)}")
            print(f"PARTS: {parts}")
            #if re.match(r'^[A-Z]{1,2}$', parts[0]):
            if re.match(r'^[A-Z]{1,2}$', first_field):
                #row_id = parts[id_idx]
                row_id = first_field
                
                # Pull protocol safely using our dynamic index mapping
                row_protocol = parts[protocol_idx] if len(parts) > protocol_idx else ""
                row_desc = ""

                # 1. Inline extraction layout (The new user formats)
                if desc_idx is not None and len(parts) > desc_idx:
                    # Keep it only if it doesn't look like a date string fallback
                    if not re.search(r'\d{2}/\d{2}/\d{2}', parts[desc_idx]):
                        row_desc = parts[desc_idx]

                # 2. Separate line text layout (Your format)
                # If no inline description was found, parse downward looking for explicit "Description:" rows
                if not row_desc:
                    # Look ahead for a matching multi-line item block marker up until the next ID
                    current_line_idx = lines.index(line) + 1
                    while current_line_idx < len(lines):
                        next_line = lines[current_line_idx]
                        # Stop looking if we accidentally hit the footer block or the next Specimen row
                        if re.match(r'^(Questions|Order Question|[A-Z]{1,2}\s)', next_line, re.IGNORECASE):
                            break
                        
                        if next_line.lower().startswith("description:"):
                            row_desc = next_line.split(":", 1)[1].strip()
                            break
                        current_line_idx += 1

                # If we successfully extracted standard structural blocks, register it
                if row_id and row_protocol:
                    parts_dict[row_id] = [row_protocol, row_desc]

        
        print(
            f"DEBUG SPECIMEN: "
            f"row_id={repr(row_id)}, "
            f"row_protocol={repr(row_protocol)}, "
            f"row_desc={repr(row_desc)}"
        )

        if not parts_dict:
            print(f"ERROR: Parser failed to extract any specimens. Raw clipboard: \n============== \n{computer_control.grab_clipboard()} \n==============\n")
            
        return parts_dict

    def run_safe_automation(self):
        stop_event = threading.Event()
        monitor_thread = threading.Thread(target=self.monitor_window, args=(stop_event,), daemon=True)
        monitor_thread.start()
        
        i=0
        while i < 3:
            try:
                self.check_epic_active()
                if self.get_specimens():
                    if self.process_specimens():
                        return self.process_specimens()
                    else:
                        i += 1
                        print(f"WARN: Failed to process specimens on attempt {i}. Retrying")
                else:
                    i += 1
                    print(f"WARN: Failed to get specimens on attempt {i}. Retrying")
                if not i < 3:
                    print(f"ERROR: Failed to get specimens after {i} attempts. Please re-run program.")
            finally:
                stop_event.set()
                monitor_thread.join()
    
    def input_dictation(self, box_hotkey, dictation):
        try:
            self.reactivate_epic()
            mouse_listener = pynput.mouse.Listener(suppress=True)
            mouse_listener.start()
            keyboard.press_and_release(box_hotkey)
            time.sleep(0.05)
            keyboard.press_and_release("ctrl+a")
            time.sleep(0.05)
            computer_control.set_clipboard(dictation)
            keyboard.press_and_release('ctrl+v')
            time.sleep(0.05)
        finally:
            mouse_listener.stop()
    
    def select_drop_down_template(self, box_hotkey, down_press):
        microscopic_comment = "{Microscopic or Digitally Reviewed:68854}"
        try:
            self.reactivate_epic()
            mouse_listener = pynput.mouse.Listener(suppress=True)
            mouse_listener.start()
            keyboard.press_and_release(box_hotkey)
            computer_control.set_clipboard(microscopic_comment)
            time.sleep(0.05)
            keyboard.press_and_release("ctrl+a")
            time.sleep(0.05)
            computer_control.press_and_release("ctrl+v")
            time.sleep(0.05)
            keyboard.press_and_release("f2")
            for _ in range(down_press): 
                time.sleep(0.1)
                keyboard.press_and_release("down")
            time.sleep(0.2)
            keyboard.press_and_release("enter")
            time.sleep(0.1)
        except:
            print(f"ERROR: Issue placing microscopic description. Settings: box_hotkey: {box_hotkey}, down_press: {down_press}")
        finally:
            mouse_listener.stop()

def main():
    ec = EpicControlNative()
    start_time = time.perf_counter()
    #ec.navigate_to_specimens()
    #ec.click_specimen_coords()
    #ec.copy_all_specimens()
    print(f"TESTING: status of get_specimens = {ec.get_specimens()}")
    print(f"TESTING: status of process_specimens = {ec.process_specimens()}")
    #print(f"INFO: safe_automation results: {ec.run_safe_automation()}")
    #ec.select_drop_down_template("alt+6", 3)
    
    end_time = time.perf_counter()
    print(f"INFO: The script took {end_time - start_time:.4f} seconds to run.")

if __name__ == "__main__":
    main()