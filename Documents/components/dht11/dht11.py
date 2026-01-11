import RPi.GPIO as GPIO
import time
import threading

DHT_PIN = 4

GPIO.setmode(GPIO.BCM)

class DHT11Sensor:
    def __init__(self, pin):
        self.pin = pin
        self.temperature = None
        self.humidity = None
        self.last_update = 0
        self.running = False

        GPIO.setmode(GPIO.BCM)

    def _read_raw(self):
        GPIO.setup(self.pin, GPIO.OUT)
        GPIO.output(self.pin, GPIO.HIGH)
        time.sleep(0.05)
        GPIO.output(self.pin, GPIO.LOW)
        time.sleep(0.02)
        GPIO.output(self.pin, GPIO.HIGH)
        GPIO.setup(self.pin, GPIO.IN, pull_up_down=GPIO.PUD_UP)

        count = 0
        while GPIO.input(self.pin) == GPIO.LOW:
            count += 1
            if count > 3000:
                return None
        count = 0
        while GPIO.input(self.pin) == GPIO.HIGH:
            count += 1
            if count > 3000:
                return None

        data = []
        for _ in range(40):
            count = 0
            while GPIO.input(self.pin) == GPIO.LOW:
                count += 1
                if count > 3000:
                    break

            start_time = time.time()
            count = 0
            while GPIO.input(self.pin) == GPIO.HIGH:
                count += 1
                if count > 3000:
                    break
            end_time = time.time()

            if(end_time - start_time) > 0.00005:
                data.append(1)
            else:
                data.append(0)

        if len(data) < 40:
            return None

        humidity_byte = 0
        humidity_point_byte = 0
        temperature_byte = 0
        temperature_point_byte = 0
        checksum_byte = 0

        for i in range(8):
            humidity_byte += data[i] << (7 - i)
            humidity_point_byte += data[8 + i] << (7 - i)
            temperature_byte += data[16 + i] << (7 - i)
            temperature_point_byte += data[24 + i] << (7 - i)
            checksum_byte += data[32 + i] << (7 - i)

        check = (humidity_byte + humidity_point_byte + temperature_byte + temperature_point_byte) & 0xFF

        if check == checksum_byte:
            if temperature_byte <= 100 and humidity_byte <= 100:
                return (humidity_byte, temperature_byte)

        return None

    def _loop(self):
        while self.running:
            result = self._read_raw()
            if result:
                (self.humidity, self.temperature) = result
                self.last_update = time.time()
                time.sleep(2)
            else:
                time.sleep(0.1)

    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self._loop, daemon=True)
        self.thread.start()

        print('DHT11 pornit')

        while self.temperature is None:
            time.sleep(0.1)

    def stop(self):
        self.running = False
        if hasattr(self, 'thread'):
            self.thread.join()

    def get_data(self):
        is_stale = (time.time() - self.last_update) > 10

        return {
            'temp' : self.temperature,
            'hum' : self.humidity,
            'valid': not is_stale,
            'timestamp': self.last_update
        }

def read_dht11():
    GPIO.setup(DHT_PIN, GPIO.OUT)

    GPIO.output(DHT_PIN, GPIO.HIGH)
    time.sleep(0.05)
    GPIO.output(DHT_PIN, GPIO.LOW) # min 18ms pe low
    time.sleep(0.02)
    GPIO.output(DHT_PIN, GPIO.HIGH)

    GPIO.setup(DHT_PIN, GPIO.IN, pull_up_down=GPIO.PUD_UP)

    # asteptam sa treaca semnalul low al senzorului, dupa care high
    count = 0
    while GPIO.input(DHT_PIN) == GPIO.LOW:
        count += 1
        if count > 3000: break

    count = 0
    while GPIO.input(DHT_PIN) == GPIO.HIGH:
        count += 1
        if count > 3000: break

    data = []
    for _ in range(40):
        count = 0
        while GPIO.input(DHT_PIN) == GPIO.LOW:
            count += 1
            if count > 3000:
                break
        pulse_start = time.time()
        count = 0
        while GPIO.input(DHT_PIN) == GPIO.HIGH:
            count += 1
            if count > 3000:
                break
        pulse_end = time.time() 

        if(pulse_end - pulse_start) > 0.00005:
            data.append(1)
        else:
            data.append(0)

    if len(data) < 40:
        print('Eroare la citirea datelor')
        return None
    
    humidity_bit = data[0:8]
    humidity_point_bit = data[8:16]
    temperature_bit = data[16:24]
    temperature_point_bit = data[24:32]
    checksum_bit = data[32:40]

    humidity = 0
    humidity_point = 0
    temperature = 0
    temperature_point = 0
    checksum = 0


    for i in range(8):
        humidity += humidity_bit[i] << (7 - i)
        humidity_point += humidity_point_bit[i] << (7 - i)
        temperature += temperature_bit[i] << (7 - i)
        temperature_point += temperature_point_bit[i] << (7 - i)
        checksum += checksum_bit[i] << (7 - i)

    if ((humidity + humidity_point + temperature + temperature_point) & 0xFF) == checksum:
        if humidity <= 100 and temperature <= 100:
            return (humidity, temperature)
        else:
            return None
    else:
        print('Suma de control nu se potriveste!')
        return None

def main():
    sensor = DHT11Sensor(DHT_PIN)

    try:
        sensor.start()

        while True:
            data = sensor.get_data()

            if data['valid']:
                print(f"Main Loop: Temp={data['temp']}C, Hum={data['hum']}%")
            else:
                print(f"Main Loop: Atentie - date invechite sau senzor deconectat!")
            time.sleep(1)

    except KeyboardInterrupt:
        print('Oprire')
        sensor.stop()
        GPIO.cleanup()

if __name__ == '__main__':
    main()
