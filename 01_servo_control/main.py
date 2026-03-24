from machine import Pin, PWM
import time

# Configure the PWM pin for the servo (e.g., GPIO 15)
# Note: Most standard servos operate at 50Hz.
servo_pin = Pin(15)
servo_pwm = PWM(servo_pin, freq=50)

# The duty cycle controls the position of the servo.
# For a 50Hz signal (20ms period):
# - ~1ms pulse width (Duty cycle ~ 5%)   = 0 degrees
# - ~1.5ms pulse width (Duty cycle ~ 7.5%) = 90 degrees
# - ~2ms pulse width (Duty cycle ~ 10%)  = 180 degrees
#
# Duty cycle values in MicroPython range from 0 to 1023 (or 65535 for 16-bit).
# 5% of 1023 = ~51
# 10% of 1023 = ~102
# Adjust these min/max values depending on your specific servo model.

MIN_DUTY = 40  # 0 degrees (approximately)
MAX_DUTY = 115 # 180 degrees (approximately)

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
    print(f"Setting angle: {angle} (Duty: {duty})")

def sweep():
    """Sweeps the servo back and forth between 0 and 180 degrees."""
    print("Sweeping 0 to 180 degrees...")
    for angle in range(0, 181, 10): # Move in increments of 10 degrees
        set_angle(angle)
        time.sleep_ms(100) # Small delay to give servo time to move
        
    print("Sweeping 180 to 0 degrees...")
    for angle in range(180, -1, -10):
        set_angle(angle)
        time.sleep_ms(100)

if __name__ == "__main__":
    print("Starting servo control example. Press Ctrl+C to stop.")
    try:
        while True:
            sweep()
            time.sleep(1) # Wait 1 second before sweeping again
            
    except KeyboardInterrupt:
        print("Stopping...")
        # Turn off PWM to save power and prevent jitter
        servo_pwm.deinit()
