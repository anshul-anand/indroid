from src.motors.motor_driver import MotorDriver
from src.config.motor_pins import RIGHT_PINS
import time 



right = MotorDriver(**RIGHT_PINS)

print("Right Forward")
right.move_forward(60)
time.sleep(2)

right.move_backwards(60)
time.sleep(2)

right.stop()