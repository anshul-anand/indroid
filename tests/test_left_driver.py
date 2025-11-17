from src.motors.motor_driver import MotorDriver
from src.config.motor_pins import LEFT_PINS
import time 

left = MotorDriver(**LEFT_PINS)

print("LEFT forward")
left.move_forward(60)
time.sleep(2)

print("LEFT backward")
left.move_backwards(60)
time.sleep(2)

left.stop()