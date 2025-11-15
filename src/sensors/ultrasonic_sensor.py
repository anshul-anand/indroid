import RPi.GPIO as GPIO,time

class UltrasonicSensor():

    def __init__(self,trig_pin, echo_pin):
        self.trig = trig_pin
        self.echo = echo_pin


        GPIO.setup(self.trig,GPIO.OUT)
        GPIO.setup(self.echo,GPIO.IN)


    def get_distance(self):
        GPIO.output(self.trig,True)
        time.sleep(0.00001)
        GPIO.output(self.trig,False)

        start = time.time()
        timeout = start + 0.05

        while GPIO.input(self.echo) == 0  and time.time() < timeout:
            start = time.time()

        while GPIO.input(self.echo) == 1 and time.time() < timeout:
            stop = time.time()

        elapsed = stop - start
        return round((elapsed * 34300)/2,1)
    
    