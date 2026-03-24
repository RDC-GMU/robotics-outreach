# Robotics Outreach

Welcome to the Robotics Outreach repository! This project contains examples and installation scripts for building beginner-friendly robots using the **ESP32 WROOM** development board and **MicroPython**.

## What's Included

*   **`scripts/`**: Automated installation scripts (`install.sh` for macOS/Linux, `install.bat` for Windows) to quickly download and flash the correct MicroPython firmware (v1.27.0) onto your ESP32 boards.
*   **`01_servo_control/`**: A basic example demonstrating how to control an RC servo motor using Hardware PWM. Perfect for learning how to move robot arms or steering mechanisms.
*   **`02_ultrasonic_radar/`**: A "Radar" example using an HC-SR04 ultrasonic distance sensor mounted on a servo motor. It sweeps the sensor back and forth to map distances, mimicking a radar scanner.
*   **`03_gameboy_controller/`**: A custom gamepad using an analog joystick module and discrete buttons to control PC Gameboy emulators (like VisualBoyAdvance or mGBA). Great for playing games like Pokémon Emerald with your own hardware!
*   **`04_yolo_object_detection/`**: A pure PC-based example using a USB webcam and AI (Ultralytics YOLOv8) to perform real-time object detection. A great starting point for computer vision concepts before integrating them with robotics!


## Getting Started

### 1. Flash MicroPython onto your ESP32
Before running any code, you need to install the MicroPython firmware on your ESP32. 

**Requirements:**
*   Python 3 installed on your computer.
*   The ESP32 connected via USB.

**Windows:**
1. Open Command Prompt or PowerShell.
2. Navigate to this repository.
3. Run `scripts\install.bat`.

**macOS/Linux:**
1. Open Terminal.
2. Navigate to this repository.
3. Run `chmod +x scripts/install.sh` (if you haven't already).
4. Run `./scripts/install.sh`.

The script will automatically install `esptool`, download the v1.27.0 firmware, erase the board, and flash the new firmware.

### 2. Uploading Code
Once the board is flashed, you need to upload the Python files to the ESP32. We have provided automated upload scripts that use the official `mpremote` tool!

**Windows:**
1. Open Command Prompt or PowerShell.
2. Navigate to this repository.
3. Run `scripts\upload.bat`.
4. The script will ask which example folder you want to upload (e.g., type `01_servo_control`).

**macOS/Linux:**
1. Open Terminal.
2. Navigate to this repository.
3. Run `./scripts/upload.sh`.
4. The script will prompt you to type the name of the folder you want to upload.

*(Alternatively, you can manually upload the `main.py` files using an IDE like **[Thonny](https://thonny.org/)**).*

### 3. ESP32 Pinout Recommendations
When wiring your robots, try to use these general-purpose GPIO pins:
`13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 25, 26, 27, 32, 33`

*Note: Avoid pins 34-39 (input-only, no pull-ups) and pins 0, 2, 5, 12 (strapping pins that can prevent the board from booting if pulled high/low incorrectly).*
