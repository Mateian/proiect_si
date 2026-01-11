import adafruit_dht
import board
import time

dht_device = adafruit_dht.DHT11(board.D4)

while True:
    try:
        temperature = dht_device.temperature
        humidity = dht_device.humidity

        if humidity is not None and temperature is not None:
            print(f'Temp={temperature:0.1f} C | Humidity={humidity:0.1f}%')

    except RuntimeError as error:
        print(f'Eroare: {error.args[0]}')
        time.sleep(2.0)
        continue;
    except Exception as error:
        dht_device.exit()
        raise error

    time.sleep(2.0)
