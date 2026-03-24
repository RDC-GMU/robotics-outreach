import machine
import time

# --- Hardware Configuration ---
# 1. Analog Joystick Module
# Provide VCC (3.3V) and GND to the module.
# Connect VRx to GPIO 34 (Analog In)
# Connect VRy to GPIO 35 (Analog In)
# Connect SW to GPIO 32 (Digital In)
VRX_PIN = 34
VRY_PIN = 35
JOY_BTN_PIN = 32

# 2. Discrete Buttons (A, B, X, Y, L, R, START, SELECT)
# We will use internal PULL_UP resistors, so the button should connect the pin directly to GND.
BUTTON_PINS = {
    "A": 25,
    "B": 26,
    "X": 13,
    "Y": 16,
    "L": 17,
    "R": 18,
    "START": 27,
    "SELECT": 14,
    "JOY_BTN": JOY_BTN_PIN # Map the joystick click to an action
}

# --- Initialize Hardware ---
# Set up Analog to Digital Converters (ADC) for the X and Y axes
adc_x = machine.ADC(machine.Pin(VRX_PIN))
adc_y = machine.ADC(machine.Pin(VRY_PIN))

# Set attenuation to 11dB to read the full 0-3.3V range
adc_x.atten(machine.ADC.ATTN_11DB)
adc_y.atten(machine.ADC.ATTN_11DB)

# Initialize buttons as inputs with internal pull-up resistors
buttons = {}
for name, pin_num in BUTTON_PINS.items():
    buttons[name] = machine.Pin(pin_num, machine.Pin.IN, machine.Pin.PULL_UP)

# State tracking dictionaries
button_states = {name: False for name in BUTTON_PINS}
joystick_states = {"UP": False, "DOWN": False, "LEFT": False, "RIGHT": False}

# ADC read_u16() returns values from 0 to 65535.
# A resting joystick is around 32768.
# We set thresholds to determine when the stick is pushed far enough.
THRESHOLD_LOW = 20000
THRESHOLD_HIGH = 45000
HYSTERESIS = 5000 # Prevents rapid toggling (jitter) when holding the stick at the edge

# Debounce delay (milliseconds)
DEBOUNCE_MS = 20

# 3. Onboard LED for status heartbeat (usually GPIO 2)
led = machine.Pin(2, machine.Pin.OUT)
last_blink = time.ticks_ms()
BLINK_INTERVAL = 500

print("ESP32 Gameboy Controller (with Joystick) Started!")
print("Waiting for input...")

try:
    while True:
        # --- 1. Read Analog Joystick ---
        x_val = adc_x.read_u16()
        y_val = adc_y.read_u16()
        
        # Determine discrete directions based on analog thresholds.
        # We use hysteresis to prevent rapid toggling if the stick hovers at the threshold.
        current_joy = {
            "LEFT": x_val < (THRESHOLD_LOW + HYSTERESIS if joystick_states["LEFT"] else THRESHOLD_LOW),
            "RIGHT": x_val > (THRESHOLD_HIGH - HYSTERESIS if joystick_states["RIGHT"] else THRESHOLD_HIGH),
            "UP": y_val < (THRESHOLD_LOW + HYSTERESIS if joystick_states["UP"] else THRESHOLD_LOW),
            "DOWN": y_val > (THRESHOLD_HIGH - HYSTERESIS if joystick_states["DOWN"] else THRESHOLD_HIGH)
        }
        
        # Check if any direction state has changed
        for d, is_pressed in current_joy.items():
            if is_pressed != joystick_states[d]:
                joystick_states[d] = is_pressed
                state_str = "PRESSED" if is_pressed else "RELEASED"
                # Send the command over serial to the host PC script
                print(f"GBA:{d}:{state_str}")

        # --- 2. Read Discrete Buttons ---
        for name, pin in buttons.items():
            # Because of the PULL_UP resistor, 0 (False) means the button is pressed.
            is_pressed = not pin.value()
            
            # Check if the button state has changed since we last checked
            if is_pressed != button_states[name]:
                button_states[name] = is_pressed
                state_str = "PRESSED" if is_pressed else "RELEASED"
                print(f"GBA:{name}:{state_str}")
                
        # --- 3. Heartbeat LED ---
        current_ticks = time.ticks_ms()
        if time.ticks_diff(current_ticks, last_blink) >= BLINK_INTERVAL:
            led.value(not led.value())
            last_blink = current_ticks

        # Small delay to prevent overwhelming the serial connection
        time.sleep_ms(DEBOUNCE_MS)

except KeyboardInterrupt:
    print("Controller stopped.")
