import RPi.GPIO as GPIO

class MotorDriver:
    def __init__(self,AIN1,AIN2,PWMA,BIN1,BIN2,PWMB, STBY):
        GPIO.setmode(GPIO.BCM)

        self.pins = {
            "AIN1":AIN1, "AIN2":AIN2, "PWMA":PWMA,
            "BIN1":BIN1, "BIN2":BIN2, "PWMB":PWMB,
            "STBY":STBY
        }

        ## setup pins 
        for pin in self.pins.values():
            GPIO.setup(pin,GPIO.OUT)
            GPIO.output(pin,GPIO.LOW)
        
        # Enable Driver 
        GPIO.output(self.pins["STBY"],GPIO.HIGH)

        ## setup pwm channels 

        self.pwma = GPIO.PWM(self.pins["PWMA"],1000)
        self.pwmb = GPIO.PWM(self.pins["PWMB"],1000)
        self.pwma.start(0)
        self.pwmb.start(0)


    def move(self,direction,speed=80):
        if direction == "forward":
            self._set_dir(True)
        elif direction == "backward":
            self._set_dir(False)
        elif direction == "stop":
            self.stop()
            return
        
        self.pwma.ChangeDutyCycle(speed)
        self.pwmb.ChangeDutyCycle(speed)

    def _set_dir(self,forward=True):
        if forward:
            GPIO.output(self.pins["AIN1"],GPIO.HIGH)
            GPIO.output(self.pins["AIN2"],GPIO.LOW)
            GPIO.output(self.pins["BIN1"],GPIO.HIGH)
            GPIO.output(self.pins["BIN2"],GPIO.LOW)
        else:
            GPIO.output(self.pins["AIN1"],GPIO.LOW)
            GPIO.output(self.pins["AIN2"],GPIO.HIGH)
            GPIO.output(self.pins["BIN1"],GPIO.LOW)
            GPIO.output(self.pins["BIN2"],GPIO.HIGH)

    
    def stop(self):
        self.pwma.ChangeDutyCycle(0)
        self.pwma.ChangeDutyCycle(0)
    
    def cleanup(self):
        self.stop()
        self.pwma.stop()
        self.pwmb.stop()
        GPIO.cleanup()

        

    