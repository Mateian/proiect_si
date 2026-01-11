import RPi.GPIO as GPIO

from components.dht11 import DHT11Sensor
from components.dcmotor import DCMotor

LED_PIN = 21
DHT_PIN = 4

sensor = None
motor = None

def init():
    GPIO.setwarnings(False)
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(LED_PIN, GPIO.OUT)

    global motor
    motor = DCMotor()

    global sensor
    try:
        sensor = DHT11Sensor(DHT_PIN)
        sensor.start()
        print('Init - Success')
    except Exception as e:
        print(f'Eroare: {e}')

def cleanup():
    if sensor:
        sensor.stop()
    GPIO.output(LED_PIN, GPIO.LOW)
    motor.cleanup()

def processReceivedData(data):
    if data == 'F' or data == 'B':
        motor.runMotor(data)
        motor.setSpeed(75)

    if data == 'L':
        GPIO.output(LED_PIN, GPIO.HIGH)
    if data == 'R':
        GPIO.output(LED_PIN, GPIO.HIGH)

    if data == 'S':
        GPIO.output(LED_PIN, GPIO.LOW)
        motor.stopMotor()

def getTemperature():
    if sensor:
        data = sensor.get_data()
        if data['valid']:
            return data['temp']
    return 'NaN'

def getHumidity():
    if sensor:
        data = sensor.get_data()
        if data['valid']:
            return data['hum']
    return 'NaN'

def getCoordinates():
    return ('0.0', '0.0')

def getSonarData():
    return ('NaN')
