import RPi.GPIO as GPIO
import time

# GPIO mode and pin setup
GPIO.setmode(GPIO.BCM)

# Assign GPIO pins for the sensor
TRIG_PIN = 18  # Trigger pin (GPIO 18, pin 12 on Raspberry Pi)
ECHO_PIN = 24  # Echo pin (GPIO 24, pin 18 on Raspberry Pi)

# Set up GPIO direction (IN/OUT)
GPIO.setup(TRIG_PIN, GPIO.OUT)
GPIO.setup(ECHO_PIN, GPIO.IN)

def measure_distance():
    # Ensure trigger is low before starting
    GPIO.output(TRIG_PIN, False)
    time.sleep(0.1)  # Short delay to settle the sensor

    # Send trigger pulse (at least 10 microseconds for SRO4M-2)
    GPIO.output(TRIG_PIN, True)
    time.sleep(0.00001)  # Trigger pulse of 10Âµs
    GPIO.output(TRIG_PIN, False)

    # Wait for echo start (with a timeout)
    pulse_start = time.time()
    timeout = pulse_start + 1  # 1-second timeout to avoid hanging
    while GPIO.input(ECHO_PIN) == 0:
        pulse_start = time.time()
        if pulse_start > timeout:
            print("Timeout: No echo detected (start)")
            return None

    # Wait for echo end (with a timeout)
    pulse_end = time.time()
    timeout = pulse_end + 1  # 1-second timeout to avoid hanging
    while GPIO.input(ECHO_PIN) == 1:
        pulse_end = time.time()
        if pulse_end > timeout:
            print("Timeout: No echo detected (end)")
            return None

    # Calculate pulse duration
    pulse_duration = pulse_end - pulse_start

    # Calculate distance based on pulse duration
    distance = pulse_duration * 17150  # Speed of sound in cm/s (34300 cm/s / 2)

    # Round the distance to two decimal places
    distance = round(distance, 2)

    # Return measured distance in cm
    return distance

if __name__ == "__main__":
    try:
        while True:
            distance = measure_distance()
            if distance is not None:
                print(f"Measured Distance: {distance} cm")
            else:
                print("Failed to measure distance.")
            time.sleep(1)  # Delay of 1 second between measurements
    except KeyboardInterrupt:
        print("Measurement stopped by user")
    finally:
        # Cleanup GPIO to avoid pin conflicts
        GPIO.cleanup()
