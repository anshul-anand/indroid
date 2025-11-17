import RPi.GPIO as GPIO,time

GPIO.setmode(GPIO.BCM)

class UltrasonicSensor():

    def __init__(self,trig, echo):
        self.trig = trig
        self.echo = echo


        GPIO.setup(self.trig,GPIO.OUT)
        GPIO.setup(self.echo,GPIO.IN)

        GPIO.output(self.trig,False)
        time.sleep(0.1)


    def get_distance(self):
        #trigger pulse
        GPIO.output(self.trig,True)
        time.sleep(0.00001)
        GPIO.output(self.trig,False)

        start = time.time()
        timeout = start + 0.05

        # wait for echo to go high 
        while GPIO.input(self.echo) == 0:
            start = time.time()
            if start > timeout:
                return -1 #timeout
            
        # wait for echo to go low
        stop = time.time()
        while GPIO.input(self.echo) == 1:
            stop = time.time()
            if stop > timeout:
                return -1 
            
        elapsed = stop - start
        distance_cm = (elapsed * 34300) / 2
        return round(distance_cm, 1)
    


    
    