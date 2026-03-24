import serial
import serial.tools.list_ports
import sys
import time
import evdev

# --- Configuration ---
# Map Gameboy/SNES buttons (from ESP32) to standard PC keyboard keys
# We use Linux kernel-level ecodes so the OS sees this as a REAL physical keyboard!
KEY_MAP = {
    "UP": evdev.ecodes.KEY_UP,
    "DOWN": evdev.ecodes.KEY_DOWN,
    "LEFT": evdev.ecodes.KEY_LEFT,
    "RIGHT": evdev.ecodes.KEY_RIGHT,
    "A": evdev.ecodes.KEY_A,
    "B": evdev.ecodes.KEY_B,
    "X": evdev.ecodes.KEY_X,
    "Y": evdev.ecodes.KEY_Y,
    "L": evdev.ecodes.KEY_L,
    "R": evdev.ecodes.KEY_R,
    "START": evdev.ecodes.KEY_ENTER,
    "SELECT": evdev.ecodes.KEY_BACKSPACE,
    "JOY_BTN": evdev.ecodes.KEY_SPACE    # Spacebar (useful for fast-forward in emulators)
}

def get_serial_port():
    """Finds all available COM ports and prompts the user to select one."""
    ports = serial.tools.list_ports.comports()
    if not ports:
        print("No serial ports found! Is the ESP32 connected?")
        sys.exit(1)
    
    if len(ports) == 1:
        print(f"Auto-selected port: {ports[0].device}")
        return ports[0].device
        
    print("Available ports:")
    for i, port in enumerate(ports):
        print(f"{i}: {port.device} - {port.description}")
        
    try:
        choice = int(input("Select port number: "))
        return ports[choice].device
    except (ValueError, IndexError):
        print("Invalid choice.")
        sys.exit(1)

def main():
    print("ESP32 to PC Gameboy Controller Bridge")
    print("=====================================")
    
    # 1. Connect to Serial Port
    port = get_serial_port()
    baud_rate = 115200
    print(f"Connecting to {port} at {baud_rate} baud...")
    
    try:
        ser = serial.Serial(port, baud_rate, timeout=0.1)
    except serial.SerialException as e:
        print(f"Failed to open port {port}: {e}")
        sys.exit(1)

    # 2. Virtual Keyboard using evdev
    # This creates a kernel-level virtual keyboard device that completely bypasses
    # all browser/Wayland security restrictions because the OS thinks it's hardware!
    try:
        ui = evdev.UInput(name="ESP32 Virtual Gamepad")
    except Exception as exc:
        print(f"Failed to create virtual keyboard: {exc}")
        print("Note: On Linux, ensure your user is in the 'input' group or run with sudo.")
        sys.exit(1)
    
    print("\nBridge Active! Listening for button presses from ESP32...")
    print("Make sure your Gameboy emulator window is selected and active.")
    print("Press Ctrl+C in this terminal to quit.")

    # 3. Listen Loop
    try:
        while True:
            # Read line from serial (decode, ignore errors, strip whitespace)
            line = ser.readline().decode('utf-8', errors='ignore').strip()
            
            # Format expected: GBA:<BUTTON_NAME>:<STATE>
            if line.startswith("GBA:"):
                parts = line.split(":")
                
                # Check if format is correct
                if len(parts) == 3:
                    btn_name = parts[1]
                    state = parts[2]
                    
                    # Ensure button exists in our map
                    if btn_name in KEY_MAP:
                        key_code = KEY_MAP[btn_name]
                        
                        if state == "PRESSED":
                            print(f"[PRESS] {btn_name}")
                            ui.write(evdev.ecodes.EV_KEY, key_code, 1) # 1 = Key Down
                            ui.write(evdev.ecodes.EV_SYN, evdev.ecodes.SYN_REPORT, 0)
                        elif state == "RELEASED":
                            print(f"[RELEASE] {btn_name}")
                            ui.write(evdev.ecodes.EV_KEY, key_code, 0) # 0 = Key Up
                            ui.write(evdev.ecodes.EV_SYN, evdev.ecodes.SYN_REPORT, 0)

            # Small sleep to prevent maxing out CPU thread
            time.sleep(0.01)

    except KeyboardInterrupt:
        print("\nStopping Controller Bridge...")
    finally:
        ser.close()
        ui.close()
        print("Done.")

if __name__ == "__main__":
    main()
