from src.motors.motor_driver import MotorDriver
from src.config.motor_pins import LEFT_PINS,RIGHT_PINS,ULTRASONIC_PINS
from src.sensors.ultrasonic_sensor import UltrasonicSensor
from src.audio.voice_controller import VoiceController
from src.robot.robot import Robot
import time


## --initializing hardware
left_motor = MotorDriver(**LEFT_PINS)
right_motor = MotorDriver(**RIGHT_PINS)
ultra = UltrasonicSensor(**ULTRASONIC_PINS)
voice = VoiceController("/root/vosk/vosk-model-small-en-us-0.15")


robot = Robot(left_motor,right_motor,ultra)

voice.speak("Voice control activated..")


## -- Main loop --
try:
    while True:
        result = voice.listen()
        if result is None:
            continue

        text = result.get("text","")
        if not text:
            continue

        print("Heard:",text)

        if "forward" in text:
            robot.forward()
            voice.speak("Moving Forward")
            
        elif "backward" in text:
            robot.backward()
            voice.speak("Moving backward")

        elif "left" in text:
            robot.turn_left()
            voice.speak("Turning Left")
            
        elif "right" in text:
            robot.turn_right()
            voice.speak("Turning Right")
            
        elif "stop" in text:
            robot.stop()
            voice.speak("Stopping")
            
        elif "Hello" in text:
            voice.speak("Hello! How are you!")

    #automatic Obstacle Stop
        distance = ultra.get_distance()
        if distance < 20:
            robot.stop()
            voice.speak("onstacle detected.. Stopping..") 
            time.sleep(1)

except KeyboardInterrupt:
    robot.stop()
    voice.close()
    voice.speak("Shutting Down.")
