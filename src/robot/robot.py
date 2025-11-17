import time


class Robot:
    def __init__(self,left_motor,right_motor,ultrasonic_sensor = None):
        self.left_motor = left_motor
        self.right_motor = right_motor
        self.ultrasonic_sensor = ultrasonic_sensor

    def forward(self,speed=60):
        self.left_motor.move_forward(speed)
        self.right_motor.move_forward(speed)

    def backward(self,speed=60):
        self.left_motor.move_backwards(60)
        self.right_motor.move_backwards(60)

    def stop(self):
        self.left_motor.stop()
        self.right_motor.stop()

    # turning by rotating both sides in opposite direction 

    def turn_left(self,speed=60):
        self.left_motor.move_backwards(speed)
        self.right_motor.move_forward(speed)

    def turn_right(self,speed=60):
        self.left_motor.move_forward(speed)
        self.right_motor.move_backwards(speed)

    def get_distance(self):
        if self.ultrasonic_sensor:
            return self.ultrasonic_sensor.get_distace()
        else:
            return None


