from src.motors.motor_driver import MotorDriver
from src.sensors.ultrasonic_sensor import UltrasonicSensor
from src.robot.robot import Robot

# Left Motor Driver Pin

left = MotorDriver(
    AIN1=22,AIN2=27,PWMA=18,
    BIN1=23,BIN2=24,PWMB=13,
    STBY=17
)

#Right Motor Driver Pins 
right = MotorDriver(
    AIN1=6,AIN2=12,PWMA=16,
    BIN2=20,BIN2=21,PWMB=26,
    STBY=5
)

sensor = UltrasonicSensor(trig_pin=11,echo_pin=9)
robot= Robot(left,right,sensor)

robot.move_forward(60)