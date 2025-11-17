import RPi.GPIO as GPIO
import time 

GPIO.setmode(GPIO.BCM)

class MotorDriver:
    def __init__(self,stby,ain1,ain2,pwma,bin1,bin2,pwmb):
        self.stby = stby
        self.ain1 = ain1
        self.ain2 = ain2
        self.pwma = pwma
        self.bin1 = bin1
        self.bin2 = bin2
        self.pwmb = pwmb

      # Set all pins as output
        for pin in [stby, ain1, ain2, pwma, bin1, bin2, pwmb]:
            GPIO.setup(pin, GPIO.OUT)
            GPIO.output(pin, GPIO.LOW)
            
    # PWM setup
        self.pwm_a = GPIO.PWM(self.pwma, 1000)
        self.pwm_b = GPIO.PWM(self.pwmb, 1000)
        self.pwm_a.start(0)
        self.pwm_b.start(0)

        GPIO.output(self.stby,1)  ## Enable Driver

    def move_forward(self, speed = 50):
        GPIO.output(self.ain1,1)
        GPIO.output(self.ain2,0)
        GPIO.output(self.bin1,1)
        GPIO.output(self.bin2,0)
        self.pwm_a.ChangeDutyCycle(speed)
        self.pwm_b.ChangeDutyCycle(speed)

    def move_backwards(self,speed=50):
        GPIO.output(self.ain1,0)
        GPIO.output(self.ain2,1)
        GPIO.output(self.bin1,0)
        GPIO.output(self.bin2,1)

        self.pwm_a.ChangeDutyCycle(speed)
        self.pwm_b.ChangeDutyCycle(speed)

    def stop(self):
        GPIO.output(self.stby,0)

