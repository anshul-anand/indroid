this moves back right 

>>> import RPi.GPIO as GPIO
>>> GPIO.setmode(GPIO.BCM)
>>> GPIO.setup(22, GPIO.OUT)
>>> GPIO.setup(27, GPIO.OUT)
>>> GPIO.setup(18, GPIO.OUT)
>>> GPIO.output(22, GPIO.HIGH)
>>> GPIO.output(27, GPIO.LOW)
>>> pwm = GPIO.PWM(18, 1000)
>>> pwm.start(80)



this moves back left 

> import RPi.GPIO as GPIO
>>> GPIO.setmode(GPIO.BCM)
>>> GPIO.setup(5,GPIO.OUT)
>>> GPIO.setup(6,GPIO.OUT)
>>> GPIO.setup(12,GPIO.OUT)
>>> GPIO.setup(16,GPIO.OUT)
>>> GPIO.output(5,GPIO.HIGH)
>>> GPIO.output(6,GPIO.HIGH)
>>> GPIO.output(12,GPIO.LOW)
>>> pwm = GPIO.PWM(16,1000)
>>> pwm.start(80)
>>> pwm.stop()