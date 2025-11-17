import time
import logging 
import RPi.GPIO as GPIO


from src.motors.motor_driver import MotorDriver
from src.sensors.ultrasonic_sensor import UltrasonicSensor
from src.config.motor_pins import LEFT_PINS,RIGHT_PINS,ULTRASONIC_PINS

LOG = logging.getLogger("Robot Controller")
logging.basicConfig(level=logging.INFO, format = "%(asctime)s %(levelname)s: %(message)s")


class RobotController:
    def __init__(self,LEFT_PINS,RIGHT_PINS):
        
        ## left right motors
        self.left = MotorDriver(**LEFT_PINS)
        self.right = MotorDriver(**RIGHT_PINS)

        
        # ultrasonic sensirs 
        self.ultra = UltrasonicSensor(ULTRASONIC_PINS["trig"],ULTRASONIC_PINS["echo"])


    ## basic motion 
    def forward(self,speed=50):
        self.left.move_forward(speed)
        self.right.move_forward(speed)

    def backward(self, speed=50):
        self.left.move_backwards(speed)
        self.right.move_backwards(speed)

    def stop(self):
        self.left.stop()
        self.right.stop()

    def pivot_right(self, speed=50):
        self.left.move_forward(speed)
        self.right.move_backwards(speed)

    def pivot_left(self, speed=50):
        self.left.move_backwards(speed)
        self.right.move_forward(speed)

    def get_distance(self):
        return self.ultra.get_distance()
    

    #---- Obstance avoidance loop 

    def avoid_loop(self,forward_Speed=50,back_speed=40,stop_distance_cm=20,loop_delay=0.1):
        LOG.info("starting avoi lop. Stop distance: %d",stop_distance_cm)
        try:
            while True:
                dist = self.get_distance()
                if dist in None or dist < 0:
                    dist = 999 ## fallback
                
                LOG.info("Distance: %s cm",dist)

                if dist <= stop_distance_cm:
                    LOG.info("obstacle detected!! Evasive action")
                    self.stop()
                    time.sleep(0.2)

                    self.backward(back_speed)
                    time.sleep(0.6)
                    self.stop()
                    time.sleep(0.16)

                    self.pivot_right(forward_Speed)
                    time.sleep(0.6)
                    self.stop()
                    time.sleep(0.15)

                else:
                    self.forward(forward_Speed)

                time.sleep(loop_delay)

        except KeyboardInterrupt:
            LOG.info("Stopping robot due to KeyboardInterrupt")
            self.stop()
            GPIO.cleanup()

        except Exception:
            LOG.exception("unhandled Exception")
            self.stop()
            GPIO.cleanup()
