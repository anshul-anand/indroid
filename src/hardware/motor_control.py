import RPi.GPIO as GPIO
from time import sleep


GPIO.setmode(GPIO.BCM)
GPIO.setwarning(False)

class MotorSide:
    def __init__(self,STBY,AIN1,AIN2,PWMA,BIN1,BIN2,PWMB):
        self.STBY = STBY
        self.AIN1 = AIN1
        self.AIN2 = AIN2
        self.PWMA = PWMA
        self.BIN1 = BIN1
        self.BIN2 = BIN2
        self.PWMB = PWMB

        #setup 
        GPIO.setup(self.STBY,GPIO.OUT)
        GPIO.setup(self.AIN1,GPIO.OUT)
        GPIO.setup(self.AIN2,GPIO.OUT)
        GPIO.setup(self.PWMA,GPIO.OUT)
        GPIO.setup(self.BIN1,GPIO.OUT)
        GPIO.setup(self.BIN2,GPIO.OUT)
        GPIO.setup(self.PWMB,GPIO.OUT)


        # PWM 
        self.pwmA = GPIO.PWM(self.PWMA, 1000) # 1 KHZ 
        self.pwmB = GPIO.PWM(self.PWMB, 1000)
        self.pwmA.start(0)
        self.pwmB.start(0)

        #enable Driver 
        GPIO.output(self.STDBY, GPIO.HIGH)

    def forward(self, speed=50):
        # Motor A forward 
        GPIO.output(self.AIN1, GPIO.HIGH)
        GPIO.output(self.AIN2,GPIO.LOW)
        self.pwmA.ChangeDutyCycle(speed)

        ## motor B forward
        GPIO.output(self.BIN1, GPIO.HIGH)
        GPIO.output(self.BIN2, GPIO.LOW)
        self.pwmB.ChangeDutyCycle(speed)

    
    def backward(self, speed=50):
        #Motor A backward 
        GPIO.output(self.AIN1,GPIO.LOW)
        GPIO.output(self.AIN2, GPIO.HIGH)
        self.pwmA.ChangeDutyCycle(speed)

        # motor B backward 
        GPIO.output(self.BIN1, GPIO.LOW)
        GPIO.output(self.BIN2, GPIO.HIGH)
        self.pwmB.ChangeDutyCycle(speed)

    def stop(self):
        GPIO.output(self.AIN1,GPIO.LOW)
        GPIO.output()
        

        