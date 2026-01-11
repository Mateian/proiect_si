import os
import time
import threading

class GPS:
    def __init__(self, serial='/dev/serial0', baudrate=9600):
        self.serial = serial
        self.baudrate = baudrate
        self.file = None

        self.lastLat = None
        self.lastLon = None
        self.lastTime = None

        self.running = False

    def startGPS(self):
        if not os.path.exists(self.serial):
            raise FileNotFoundError(f'Nu exista {self.serial}')

        os.system(f'stty -F {self.serial} {self.baudrate} raw -echo')
        self.file = open(self.serial, 'rb')

        self.running = True
        self.thread = threading.Thread(target=self.readData, daemon=True)
        self.thread.start()

    def stopGPS(self):
        self.running = False
        if self.file:
            self.file.close()
            self.file = None

    def convertNmeaToDecimal(self, nmeaVal, direction):
        if not nmeaVal:
            return None

        try:
            dotPos = nmeaVal.find('.')
            degrees = float(nmeaVal[:dotPos - 2])
            mins = float(nmeaVal[dotPos - 2:])
            decimal = degrees + mins / 60

            if direction in ['S', 'W']:
                decimal = -decimal

            return decimal
        except ValueError:
            return None

    def readData(self):
        while self.running:
            line = self.file.readline().decode('utf-8', errors='ignore').strip()

            if line.startswith('$GPGGA'):
                parts = line.split(',')

                if len(parts) > 6 and parts[6] != '0':
                    lat = self.convertNmeaToDecimal(parts[2], parts[3])
                    lon = self.convertNmeaToDecimal(parts[4], parts[5])
                
                    if lat is not None and lon is not None:
                        self.lastLat = lat
                        self.lastLon = lon
                        self.lastTime = time.time()



    def getCoordinates(self):
        if self.lastLat is None or self.lastLon is None:
            return None, None, None

        age = time.time() - self.lastTime
        return self.lastLat, self.lastLon, age
