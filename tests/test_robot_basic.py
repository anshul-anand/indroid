from src.motors.motor_driver import MotorDriver
from src.config.motor_pins import LEFT_PINS,RIGHT_PINS
from src.robot.robot import Robot
import time 

# setup motors 
left = MotorDriver(**LEFT_PINS)
right = MotorDriver(**RIGHT_PINS)


robot = Robot(left,right)

print("Forward")
robot.forward(60)
time.sleep(2)


print("Backward")
robot.backward(60)
time.sleep(2)

print("Turn Left")
robot.turn_left(60)
time.sleep(2)

print("Turn Right")
robot.turn_right(60)
time.sleep(2)

robot.stop()
