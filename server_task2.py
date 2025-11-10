

import socket

s = socket.socket()
host = socket.gethostname()
port = 12346

s.bind((host, port))
s.listen(1)
print('Waiting for client...')

c, addr = s.accept()
print('Got connection from', addr)

while True:
    clientMsg = c.recv(1024).decode()
    if not clientMsg:
        break
    print('Client:', clientMsg)

    serverMsg = input('Server: ')
    c.send(serverMsg.encode())

c.close()
