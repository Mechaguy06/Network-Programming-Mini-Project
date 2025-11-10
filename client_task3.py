
import socket
import threading

s = socket.socket()
host = socket.gethostname()
port = 12347

s.connect((host, port))
print('Connected to chat server. Type your message below:')

def receive_messages():
    while True:
        try:
            msg = s.recv(1024).decode()
            if msg:
                print(msg)
        except:
            break

threading.Thread(target=receive_messages).start()

while True:
    msg = input('')
    s.send(msg.encode())
