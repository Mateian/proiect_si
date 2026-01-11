import RPi.GPIO as GPIO
import time

class DCMotor:
    def __init__(self, en=25, in1=24, in2=23):
        self.en = en
        self.in1 = in1
        self.in2 = in2
        self.temp1 = 1

        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.en, GPIO.OUT)
        GPIO.setup(self.in1, GPIO.OUT)
        GPIO.setup(self.in2, GPIO.OUT)
        GPIO.output(self.in1, GPIO.LOW)
        GPIO.output(self.in2, GPIO.LOW)

        self.pwm = GPIO.PWM(self.en, 1000)
        self.pwm.start(25)

    def runMotor(self, direction='f'):
        if direction == 'F':
            GPIO.output(self.in1, GPIO.HIGH)
            GPIO.output(self.in2, GPIO.LOW)
            self.temp1 = 1
        elif direction == 'B':
            GPIO.output(self.in1, GPIO.LOW)
            GPIO.output(self.in2, GPIO.HIGH)
            self.temp1 = 0

    def stopMotor(self):
        GPIO.output(self.in1, GPIO.LOW)
        GPIO.output(self.in2, GPIO.LOW)

    def setSpeed(self, speed):
        self.pwm.ChangeDutyCycle(speed)

    def cleanup(self):
        GPIO.cleanup()

motor = DCMotor()

try:
    while True:
        motor.runMotor('F')
        motor.setSpeed(75)
except KeyboardInterrupt:
    motor.cleanup()
