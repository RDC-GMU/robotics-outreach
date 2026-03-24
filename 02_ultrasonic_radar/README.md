# 02. Ultrasonic Radar Example

This project demonstrates how to build a simple "Radar" by mounting an HC-SR04 ultrasonic distance sensor onto a standard RC servo motor. The ESP32 sweeps the servo back and forth while continuously taking distance measurements, printing the angle and distance data to the console.

## Hardware Required
*   ESP32 WROOM Development Board
*   HC-SR04 Ultrasonic Distance Sensor
*   Standard 9g Micro Servo (e.g., SG90)
*   Jumper wires
*   A mount or tape to attach the sensor to the servo horn.

## Wiring Instructions

### 1. Ultrasonic Sensor (HC-SR04)
| Sensor Pin | ESP32 Pin Connection |
| :--- | :--- |
| `VCC` | `VIN` or `5V` (The HC-SR04 requires 5V to operate reliably) |
| `Trig` | `GPIO 14` |
| `Echo` | `GPIO 12` |
| `GND` | `GND` |

*Note: The Echo pin technically outputs a 5V signal. The ESP32 pins are generally tolerant to short 5V pulses, but for long-term safety, you can use a simple voltage divider (using two resistors) on the Echo pin to drop the voltage to 3.3V before it reaches the ESP32.*

### 2. Servo Motor
| Servo Wire Color | Pin Function | ESP32 Pin Connection |
| :--- | :--- | :--- |
| **Brown** or **Black** | Ground (GND) | `GND` |
| **Red** | Power (VCC) | `VIN` or `5V` |
| **Orange** or **Yellow** | Signal | `GPIO 15` |

**Important Note on Power:** Connect both the Servo and the HC-SR04 to the `VIN` or `5V` pin, not the `3.3V` pin. The ESP32's 3.3V regulator cannot supply enough current for the servo, and the ultrasonic sensor will not read correctly below 5V.

## Code Explanation

This example uses two sets of files:
### MicroPython Files (Upload to ESP32)
1.  **`hcsr04.py`**: A lightweight, non-blocking class driver for the ultrasonic sensor.
2.  **`main.py`**: The main logic loop. It initializes the sensor and sweeps the servo from 0 to 180 degrees. At each step, it triggers the sensor, calculates the distance, and prints a formatted string `RADAR:Angle,Distance` over the serial connection.

### Host Files (Run on your Computer)
1. **`radar_api.py`**: A beginner-friendly library that hides all the complicated Pygame math and serial port connections. It provides an easy-to-use "API" for drawing shapes and text using *Polar Coordinates* (Angle and Distance)!
2. **`simple_radar.py`**: The example script that you will actually run. It uses `radar_api` to connect to the ESP32, draw the cool green radar background, fade the red blips, and plot the incoming distances.

## How to Run

### Step 1: Upload the Code to the ESP32
1.  Flash your ESP32 with MicroPython (see the `scripts/` directory).
2.  Use the `scripts/upload.sh` or `.bat` to upload the `02_ultrasonic_radar` files. 
    *(Alternatively, use Thonny IDE to save **both** `hcsr04.py` and `main.py` to your ESP32).*

### Step 2: Run the Radar on your Computer
You need Python installed on your computer to run the visualizer.

1. Open your terminal or command prompt.
2. Navigate to the `02_ultrasonic_radar` folder.
3. Install the required Python packages (`pygame` and `pyserial`):
   ```bash
   pip install -r requirements.txt
   ```
4. Run the beginner-friendly radar script:
   ```bash
   python simple_radar.py
   ```
5. The script will automatically detect available serial ports and prompt you to select the one connected to your ESP32. Type the number and hit Enter.
6. A graphical radar window will open and begin plotting red "blips" whenever the ultrasonic sensor detects an object!

### Customizing the Radar
Because we've moved the complicated Pygame code into `radar_api.py`, the `simple_radar.py` file is heavily commented and very easy for beginners to modify! 

Try opening `simple_radar.py` in a text editor and adding your own shapes or text labels. For example:
```python
# Draw a yellow line horizontally across the screen at a distance of 50cm
radar.draw_line(start_angle=0, start_dist=50, end_angle=180, end_dist=50, color=(255, 255, 0))
```
