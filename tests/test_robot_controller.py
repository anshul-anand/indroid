from src.robot.robot_controller import RobotController
from src.config.motor_pins import LEFT_PINS, RIGHT_PINS
import time

robot = RobotController(LEFT_PINS, RIGHT_PINS)

print("Testing robot forward")
robot.forward(60)
time.sleep(2)

print("Testing backward")
robot.backward(60)
time.sleep(2)

robot.stop()
