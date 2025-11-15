import time 

class Robot:

    def __init__(self, left_motor, right_motor,sensor = None):
        self.left = left_motor
        self.right = right_motor
        self.sensor = sensor

    def move_forward(self,speed = 80):
        self.left.move("forward",speed)
        self.right.move("forward",speed)

    def move_backward(self,speed=80):
        self.left.move("backward",speed)
        self.right.move("backward",speed)

    def stop(self):
        self.right.stop()
        self.left.stop()

    def turn_left(self,speed=70):
        self.left.move("backward",speed)
        self.right.move("forward",speed)

    def turn_right(self,speed=70):
        self.left.move("forward",speed)
        sef.right.move("backward",speed)

    def pivot_left(self,speed=60):
        self.left.stop()
        self.left.move("forward",speed)

    def safe_move(self,speed = 70, stop_distance=20):
        if not self.sensor:
            raise ValueError("No ultrasonic Sensor attached..")
        
        dist = self.sensor.get_distance()
        print(f"Distance: {dist} cm")

        if dist < stop_distance:
            print("⚠ Obstacle! Avoiding...")
            self.stop()
            time.sleep(0.5)
            self.move_backward(speed)
            time.sleep(1)
            self.turn_right(speed)
            time.sleep(.7)
        else: 
            self.move_forward(speed)
            

