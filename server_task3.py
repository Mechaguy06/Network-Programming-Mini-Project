
import socket
import threading

s = socket.socket()
host = socket.gethostname()
port = 12347

s.bind((host, port))
s.listen(5)
print('Chat server started...')
print('Waiting for clients...')

clients = []

def broadcast(message, sender):
    for client in clients:
        if client != sender:
            client.send(message.encode())

def handle_client(c, addr):
    print('New client connected:', addr)
    while True:
        try:
            msg = c.recv(1024).decode()
            if not msg:
                break
            print(f'{addr}: {msg}')
            broadcast(f'{addr}: {msg}', c)
        except:
            break
    c.close()
    clients.remove(c)
    print('Client disconnected:', addr)

while True:
    c, addr = s.accept()
    clients.append(c)
    threading.Thread(target=handle_client, args=(c, addr)).start()
