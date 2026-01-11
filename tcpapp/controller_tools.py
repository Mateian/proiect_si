import RPi.GPIO as GPIO

from components.dht11 import DHT11Sensor
from components.dcmotor import DCMotor
from components.servo import Servo
from components.gps import GPS

LED_PIN = 21
DHT_PIN = 4
SERVO_PIN = 17

sensor = None
motor = None
servo = None
gps = None

def init():
    GPIO.setwarnings(False)
    GPIO.setmode(GPIO.BCM)
    GPIO.setup(LED_PIN, GPIO.OUT)

    global gps
    try:
        gps = GPS()
        gps.startGPS()
    except Exception as e:
        print(f'Eroare GPS: {e}')

    global servo
    servo = Servo()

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
    servo.cleanup()
    if gps:
        gps.stopGPS()

def processReceivedData(data):
    if data == 'F' or data == 'B':
        motor.runMotor(data)
        motor.setSpeed(75)

    if data == 'L':
        if servo.angle > 0:
            servo.setAngle(servo.angle - 90)
    if data == 'R':
        if servo.angle < 180:
            servo.setAngle(servo.angle + 90)

    if "S" in data:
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
    if gps:
        lat, lon, time = gps.getCoordinates()
        if lat is not None and lon is not None and time < 20:
            return (f'{lat:.6f}', f'{lon:.6f}')
    return ('NaN', 'NaN')

def getSonarData():
    return ('NaN')
