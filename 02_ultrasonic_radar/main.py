import time
import machine
from hcsr04 import HCSR04

# --- Hardware Configuration ---

# 1. Ultrasonic Sensor (HC-SR04)
# Note: Connect VCC to 5V (VIN), GND to GND
TRIG_PIN = 14
ECHO_PIN = 12

# 2. Servo Motor
# Note: Connect VCC to 5V (VIN), GND to GND
SERVO_PIN = 15

# Initialize the sensor
sensor = HCSR04(trigger_pin=TRIG_PIN, echo_pin=ECHO_PIN)

# Initialize the servo
servo_pin = machine.Pin(SERVO_PIN)
servo_pwm = machine.PWM(servo_pin, freq=50)

# Servo calibration values (adjust if necessary)
MIN_DUTY = 40  # 0 degrees
MAX_DUTY = 115 # 180 degrees

def set_angle(angle):
    """
    Sets the servo to a specific angle (0-180).
    Maps the angle (0-180) to the duty cycle range (MIN_DUTY - MAX_DUTY).
    """
    if angle < 0:
        angle = 0
    elif angle > 180:
        angle = 180
    
    # Calculate corresponding duty cycle
    duty = int(MIN_DUTY + (MAX_DUTY - MIN_DUTY) * (angle / 180))
    servo_pwm.duty(duty)

def scan(start_angle, end_angle, step):
    """
    Sweeps the servo between two angles taking distance measurements.
    """
    # Create the range properly depending on direction
    scan_range = range(start_angle, end_angle, step)
        
    for angle in scan_range:
        set_angle(angle)
        # Give the servo a moment to reach the position
        time.sleep_ms(50)
        
        # Take a reading
        dist = sensor.distance_cm()
        
        # Format the output for the host visualizer script
        # Prefix with "RADAR:" so the host script knows it's data
        print(f"RADAR:{angle},{dist:.1f}")
        
        # Small delay before the next step
        time.sleep_ms(20)

# --- Main Logic Loop ---

if __name__ == "__main__":
    print("Starting Ultrasonic Radar...")
    print("Please open the serial monitor (or Thonny plotter) to see the data.")
    # Center the servo before starting
    set_angle(90)
    time.sleep(2)

    try:
        while True:
            # Sweep from 0 to 180 degrees in steps of 5
            scan(0, 181, 5)
            # Sweep from 180 to 0 degrees in steps of -5
            scan(180, -1, -5)

    except KeyboardInterrupt:
        print("Radar stopped.")
        # Turn off PWM to save power and prevent jitter
        servo_pwm.deinit()
