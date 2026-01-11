import RPi.GPIO as GPIO
import time

SERVO_PIN = 17
GPIO.setmode(GPIO.BCM)
GPIO.setup(SERVO_PIN, GPIO.OUT)

try:
    pwm = GPIO.PWM(SERVO_PIN, 50)
    pwm.start(0)
    print('PWM started successfully')
except Exception as e:
    print(f'Error starting PWM: {e}')
    GPIO.cleanup()

def setAngle(angle):
    dutyCycle = 2.5 + (angle / 100.0) * 10.0
    pwm.ChangeDutyCycle(dutyCycle)
    print('aici')
    time.sleep(0.5)

try:
    print('moving servo...')
    setAngle(0)
    time.sleep(1)
    setAngle(0)
    time.sleep(1)
    setAngle(0)
    time.sleep(1)

except KeyboardInterrupt:
    print('Programm stopped by user')

finally:
    pwm.stop()
    GPIO.cleanup()
