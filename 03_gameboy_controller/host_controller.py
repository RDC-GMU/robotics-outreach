import serial
import serial.tools.list_ports
import sys
import time
from pynput.keyboard import Controller, Key

# --- Configuration ---
# Map Gameboy buttons (from ESP32) to standard PC keyboard keys
# These default mappings work well for most emulators (VisualBoyAdvance, mGBA)
KEY_MAP = {
    "UP": Key.up,
    "DOWN": Key.down,
    "LEFT": Key.left,
    "RIGHT": Key.right,
    "A": 'z',         # Z key acts as 'A'
    "B": 'x',         # X key acts as 'B'
    "START": Key.enter,
    "SELECT": Key.backspace,
    "JOY_BTN": ' '    # Spacebar (useful for fast-forward in emulators)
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

    # 2. Initialize Virtual Keyboard
    keyboard = Controller()
    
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
                        key_to_press = KEY_MAP[btn_name]
                        
                        if state == "PRESSED":
                            print(f"[PRESS] {btn_name} -> Key: {key_to_press}")
                            keyboard.press(key_to_press)
                        elif state == "RELEASED":
                            print(f"[RELEASE] {btn_name} -> Key: {key_to_press}")
                            keyboard.release(key_to_press)

            # Small sleep to prevent maxing out CPU thread
            time.sleep(0.01)

    except KeyboardInterrupt:
        print("\nStopping Controller Bridge...")
    finally:
        ser.close()
        print("Done.")

if __name__ == "__main__":
    main()
