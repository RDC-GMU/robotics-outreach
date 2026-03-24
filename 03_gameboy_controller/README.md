# 03. Gameboy Controller

This project turns your ESP32 into a custom Gameboy-style game controller using a joystick module and discrete buttons. It works perfectly with emulators like **VisualBoyAdvance** or **mGBA** to play games like Pokémon Emerald on your PC!

## Hardware Required
*   ESP32 WROOM Development Board
*   Analog Joystick Module (KY-023 or similar)
*   4x Push Buttons (A, B, Start, Select)
*   Breadboard & Jumper wires

## Wiring Instructions

### 1. Joystick Module
An analog joystick is essentially two potentiometers (variable resistors) and a push button. We use the ESP32's Analog-to-Digital Converter (ADC) pins to read the X and Y positions.

| Joystick Pin | ESP32 Pin Connection | Function |
| :--- | :--- | :--- |
| `GND` | `GND` | Ground |
| `+5V` (or `VCC`) | `3V3` | Power **(Must use 3.3V for accurate ADC readings)** |
| `VRx` | `GPIO 34` | X-Axis (Analog In) |
| `VRy` | `GPIO 35` | Y-Axis (Analog In) |
| `SW` | `GPIO 32` | Joystick Click (Digital In) |

### 2. Action Buttons
For the discrete buttons, we are using the ESP32's **internal pull-up resistors**. This means you do **not** need to wire external resistors! Just wire one side of the button to the ESP32 Pin, and the other side directly to `GND`.

| Button | ESP32 Pin Connection | Wiring |
| :--- | :--- | :--- |
| **A** | `GPIO 25` | Pin -> Button -> GND |
| **B** | `GPIO 26` | Pin -> Button -> GND |
| **START** | `GPIO 27` | Pin -> Button -> GND |
| **SELECT** | `GPIO 14` | Pin -> Button -> GND |

---

## Code Explanation

This example uses two sets of files:

### MicroPython Files (Upload to ESP32)
*  **`main.py`**: Reads the analog values from the joystick (0 to 65535). If the stick is pushed past a certain threshold (e.g., `< 20000` or `> 45000`), it registers as a D-pad press. It also reads the 4 digital action buttons. When a button state changes, it prints a formatted message over the serial connection like `GBA:UP:PRESSED` or `GBA:A:RELEASED`.

### Host Files (Run on your Computer)
*  **`host_controller.py`**: A Python script that runs on your computer. It reads the serial messages from the ESP32 and uses the `pynput` library to simulate actual keyboard presses on your PC.

### Default Key Mappings
The host script translates the ESP32 inputs into the standard default keys used by most Gameboy emulators:
*   **D-Pad (Joystick):** Arrow Keys
*   **A Button:** `Z` key
*   **B Button:** `X` key
*   **START:** `Enter` key
*   **SELECT:** `Backspace` key
*   **JOY_BTN (Joystick Click):** `Spacebar` (Often used as a "fast-forward" hotkey in emulators)

---

## How to Run

### Step 1: Upload the Code to the ESP32
1.  Flash your ESP32 with MicroPython (see the `scripts/` directory).
2.  Use the `scripts/upload.sh` or `.bat` to upload the `03_gameboy_controller` files.

### Step 2: Run the PC Bridge Script
1. Open your terminal or command prompt.
2. Navigate to the `03_gameboy_controller` folder.
3. Install the required Python packages (`pyserial` and `pynput`):
   ```bash
   pip install -r requirements.txt
   ```
4. Run the bridge script:
   ```bash
   python host_controller.py
   ```
5. Select the COM port connected to your ESP32 when prompted.
6. **Open your emulator (e.g., mGBA), load up Pokemon Emerald, click on the emulator window to make sure it's active, and start playing with your custom controller!**