import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

ip = '192.168.1.61'
port = 2000

sock.connect((ip, port))
print('connected')
data = sock.recv(1024).decode()
print(data)

i = 0
while True:
    sock.send('Test'.encode())
    data = sock.recv(1024).decode()
    print(data)
    i = i + 1
    if(i == 5):
        break
