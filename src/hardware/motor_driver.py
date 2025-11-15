"""
MotorDriver for TB6612FNG controlling two motors (A and B) on one driver.
Uses RPi.GPIO software PWM.

This class is intentionally simple and safe:
- PWM duty cycle is 0-100
- Methods provide forward/backward/stop for each motor and both together
- Provides cleanup() to restore safe pin state
"""

import RPi.GPIO as GPIO 
import time
import logging 


LOG = logging.getLogger("motor_driver")
LOG.setLevel(logging.INFO)
if not LOG.handlers:
    ch = logging.StreamHandler()
    ch.setFormatter(logging.Formatter("%(asctime)s %(loglevel)s: %(messages)a"))
    LOG.addHandler(ch)

GPIO.setmode(GPIO.BCM)


class Motordriver:
    PWM_FREQ = 1000 #Hz (Software PWM)
    
    def __init__(self,pins):
        """
        pins: dict with keys:
          'STBY', 'AIN1', 'AIN2', 'PWMA', 'BIN1', 'BIN2', 'PWMB'
        Values are BCM pin numbers.
        """
        required = ('STBY', 'AIN1', 'AIN2', 'PWMA', 'BIN1', 'BIN2', 'PWMB') 
        for r in required:
            if r not in pins:
                raise ValueError(f"Missing Pin Mapping: {r}")
            
            self.pins = pins.copy()
            self._setup_gpio()
            self._create_pwm()
            self.enabled = True
            LOG.info("MotorDriver iniitalized with pins %s",self.pins)

    def _setup_gpio(self):
        # configure all the pins as output. 
        for name, pin in self.pins.items():
            GPIO.setup(pin,GPIO.OUT)
            # default is low 
            GPIO.output(pin,GPIO.LOW)
        
        #put driver out on standby
        GPIO.output(self.pins['STBY'],GPIO.HIGH)

    def _create_pwm(self):
        self._pwma = GPIO.PWM(self.pins['PWMA'],self.PWM_FREQ)
        self._pwmb = GPIO.PWM(self.pins['PWMB'], self.PWM_FREQ)
        self._pwma.start(0)
        self._pwmb.start(0)

    def _safe_duty(self,value):
        v = max(0,min(100,int(value)))
        return v
    
    # individual Motor Control
    def motor_a_forward(self,speed_percent):
        speed = self._safe_duty(speed_percent)
