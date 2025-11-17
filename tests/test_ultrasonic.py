from src.sensors.ultrasonic_sensor import UltrasonicSensor
import time

TRIG = 11
ECHO = 9

sensor = UltrasonicSensor(TRIG,ECHO)


print("Starting distance test")
for i in range(20):
    d = sensor.get_distance()
    print(f"Distance: {d} cm")
    time.sleep(0.3)

    