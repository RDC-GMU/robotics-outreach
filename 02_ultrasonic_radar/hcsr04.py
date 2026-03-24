import machine
import time

class HCSR04:
    """
    Driver to use the HC-SR04 ultrasonic distance sensor with MicroPython.
    """
    def __init__(self, trigger_pin, echo_pin, echo_timeout_us=30000):
        """
        Initializes the HC-SR04 sensor.
        
        Args:
            trigger_pin (int): The GPIO pin connected to the Trig pin.
            echo_pin (int): The GPIO pin connected to the Echo pin.
            echo_timeout_us (int): Maximum time to wait for a pulse in microseconds.
                                   30,000us is approx 5 meters.
        """
        self.echo_timeout_us = echo_timeout_us
        
        # Init trigger pin (output)
        self.trigger = machine.Pin(trigger_pin, mode=machine.Pin.OUT, pull=None)
        self.trigger.value(0)

        # Init echo pin (input)
        self.echo = machine.Pin(echo_pin, mode=machine.Pin.IN, pull=None)

    def _send_pulse_and_wait(self):
        """
        Send the pulse to trigger and listen on echo pin.
        Returns the pulse width in microseconds, or -1 if timeout.
        """
        self.trigger.value(0) # Ensure trigger is low
        time.sleep_us(5)
        self.trigger.value(1) # Send 10us HIGH pulse
        time.sleep_us(10)
        self.trigger.value(0)
        
        try:
            # Wait for a high pulse on the echo pin and measure its duration.
            # time_pulse_us() returns the duration in microseconds.
            pulse_time = machine.time_pulse_us(self.echo, 1, self.echo_timeout_us)
            return pulse_time
        except OSError as e:
            # timeout
            return -1

    def distance_cm(self):
        """
        Returns the distance in centimeters.
        Returns -1 if out of range or no echo.
        """
        pulse_time = self._send_pulse_and_wait()

        # To calculate the distance, we use the formula:
        # Distance = (Speed of Sound * Time) / 2
        # Speed of sound is approx 343 m/s or 0.0343 cm/us
        # So: Distance (cm) = (Pulse Duration (us) * 0.0343) / 2
        # This simplifies to: Distance (cm) = Pulse Duration (us) / 58.2
        if pulse_time > 0:
            return pulse_time / 58.2
        else:
            return -1
