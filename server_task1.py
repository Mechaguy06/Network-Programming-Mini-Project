

import socket

s = socket.socket()
host = socket.gethostname()
port = 12345

s.bind((host, port))

s.listen(5)
print('Server is ready...')

while True:
    c, addr = s.accept()
    print('Got connection from', addr)
    data = c.recv(1024).decode()
    print('Message from client:', data)
    c.close()
