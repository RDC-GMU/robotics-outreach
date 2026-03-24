# 01. Servo Control Example

This example demonstrates how to control a standard RC servo motor using the ESP32 WROOM and MicroPython's Hardware PWM (Pulse Width Modulation) feature.

## Hardware Required
*   ESP32 WROOM Development Board
*   Standard 9g Micro Servo (e.g., SG90)
*   Jumper wires

## Wiring Instructions

| Servo Wire Color | Pin Function | ESP32 Pin Connection |
| :--- | :--- | :--- |
| **Brown** or **Black** | Ground (GND) | Any `GND` pin |
| **Red** | Power (VCC) | `VIN` or `5V` (Do **not** use 3.3V, servos need more power) |
| **Orange** or **Yellow** | Signal | `GPIO 15` |

**Important Note on Power:** Standard servos draw a significant amount of current, especially when starting or under load. Connecting the servo's power (red wire) to the `3.3V` pin on the ESP32 may cause the board to reset due to a brown-out condition. Always connect the servo to the `VIN` or `5V` pin, which draws power directly from the USB connection or external power supply.

## Code Explanation

The `main.py` script uses the `machine.PWM` module. Servos expect a specific type of PWM signal:
*   **Frequency:** 50Hz (a pulse every 20 milliseconds).
*   **Pulse Width:** Varies between approximately 1ms (0 degrees) and 2ms (180 degrees).

In MicroPython, the `duty` cycle is represented by a 10-bit value (0 to 1023). 
*   5% of 1023 is ~51 (1ms pulse)
*   10% of 1023 is ~102 (2ms pulse)

The script maps the requested angle (0-180) to these duty cycle values to sweep the servo back and forth. You may need to slightly adjust the `MIN_DUTY` and `MAX_DUTY` constants in `main.py` depending on the exact brand of servo you are using.

## How to Run
1.  Ensure your ESP32 is flashed with MicroPython (see the `scripts/` directory).
2.  Open Thonny IDE.
3.  Save the `main.py` file to your ESP32.
4.  Run the script. The servo should begin sweeping back and forth.
