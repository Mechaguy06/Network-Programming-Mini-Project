

import socket

s = socket.socket()
host = socket.gethostname()
port = 12346

s.connect((host, port))

while True:
    msg = input('Client: ')
    s.send(msg.encode())

    data = s.recv(1024).decode()
    print('Server:', data)

s.close()
