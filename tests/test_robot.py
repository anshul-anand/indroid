import time
from src.motors.motor_driver import LeftMotorDriver
from src.motors.right_motor_driver import RightMotorDriver
from src.sensors.ultrasonic_sensor import UltrasonicSensor
from src.robot.robot import Robot

# Pins for your setup
STBY = 7

# Left motor pins
AIN1 = 5
AIN2 = 6
PWMA = 13

# Right motor pins
BIN1 = 23
BIN2 = 24
PWMB = 18

# Ultrasonic pins
TRIG = 20
ECHO = 21

left = LeftMotorDriver(STBY, AIN1, AIN2, PWMA)
right = RightMotorDriver(STBY, BIN1, BIN2, PWMB)
ultra = UltrasonicSensor(TRIG, ECHO)

r = Robot(left, right, ultra)

print("Moving forward for 2 seconds…")
r.forward(40)
time.sleep(2)

print("Reading distance:")
print("Distance:", r.get_distance(), "cm")

print("Stopping.")
r.stop()
