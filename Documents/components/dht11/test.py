from dht11 import DHT11Sensor
import RPi.GPIO as GPIO
import time

DHT_PIN = 4

GPIO.setmode(GPIO.BCM)

sensor = DHT11Sensor(DHT_PIN)

try:
    sensor.start()

    while True:
        data = sensor.get_data()

        if data['valid']:
            print(f"Temp={data['temp']}C\tHum={data['hum']}%")
        else:
            print('eroare')
        
        time.sleep(1)
except KeyboardInterrupt:
    print('oprire')
    sensor.stop()
    GPIO.cleanup()
