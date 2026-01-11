import RPi.GPIO as GPIO
import time

class Servo:
    def __init__(self, pin=17):
        self.pin = pin

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.pin, GPIO.OUT)

        self.angle = 90
        self.pwm = GPIO.PWM(pin, 50)
        self.pwm.start(0)
        self.active = False

    def angleDuty(self, angle):
        return 2.5 + (angle / 180.0) * 10

    def setAngle(self, angle):
        angle = max(0, min(180, angle))
        if angle != self.angle:
            self.angle = angle
            dutyCycle = self.angleDuty(angle)
            self.pwm.ChangeDutyCycle(dutyCycle)
            self.active = True
            time.sleep(0.3)
            self.pwm.ChangeDutyCycle(0)
            self.active = False

    def cleanup(self):
        self.pwm.stop()
        GPIO.cleanup()
