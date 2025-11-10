

import socket

s = socket.socket()
host = socket.gethostname()
port = 12345

s.connect((host, port))

msg = input('Enter your message: ')
s.send(msg.encode())

s.close()
