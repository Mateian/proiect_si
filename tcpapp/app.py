import socket
import controller_tools as ct
import RPi.GPIO as GPIO
import threading
import time

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
port = 2000
ip = '0.0.0.0'
addr = (ip, port)

def sendData(clientSocket):
    time.sleep(2)
    while True:
        try:
            if clientSocket.fileno() == -1:
                print('Clientul nu mai este conectat...')
                break

            temperature = ct.getTemperature()
            humidity = ct.getHumidity()
            (latitude, longitude) = ct.getCoordinates()
            sonar = ct.getSonarData()

            dataTransmit = f'Temp: {temperature}\nHumidity: {humidity}\nLatitude: {latitude}\nLongitude: {longitude}\nSonar: {sonar}\n'

            clientSocket.sendall(dataTransmit.encode())
            time.sleep(3)
        except (ConnectionResetError, BrokenPipeError):
            print('Clientul s-a deconectat')
            break

try:
    sock.bind(addr)
    print(f'Serverul a pornit pe portul {port}...')

    ct.init()

    sock.listen(1)
    while True:
        (clientSocket, clientAddr) = sock.accept()
        print(f'{clientAddr}: Conectat')
        clientSocket.send("CONNECTED\n".encode())

        threading.Thread(target=sendData, args=(clientSocket,), daemon=True).start()

        try:
            while True:
                data = clientSocket.recv(1024).decode().strip()
                if not data:
                    break
                if data == 'q':
                    break

                print(f'{clientAddr} a trimis: {data}')
                
                ct.processReceivedData(data)
                
                clientSocket.sendall("OK\n".encode())
        

        except (ConnectionResetError, BrokenPipeError):
            print(f'{clientAddr}: Deconectat fortat')
        finally:
            print(f'{clientAddr}: Deconectat')
            clientSocket.close();
except KeyboardInterrupt:
    print('Oprire server...')
finally:
    ct.cleanup()
    sock.close()
    GPIO.cleanup()
