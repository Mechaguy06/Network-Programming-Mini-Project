import socket
import threading
import sys

s = socket.socket()
host = socket.gethostname()
port = 12347

s.bind((host, port))
s.listen(5)
print('Skibidi chat server started...')
print('Waiting for Skibidiers...')

clients = []
client_names = {}
client_count = 0
running = True

def broadcast(message, sender):
    for client in clients:
        if client != sender:
            try:
                client.send(message.encode())
            except:
                clients.remove(client)
                client.close()

def handle_client(c, name):
    print(f'{name} connected.')
    while True:
        try:
            msg = c.recv(1024).decode()
            if not msg:
                break
            print(f'{name}: {msg}')
            broadcast(f'{name}: {msg}', c)
        except:
            break
    c.close()
    if c in clients:
        clients.remove(c)
    print(f'{name} disconnected.')

def exit_listener():
    global running
    while True:
        cmd = input()
        if cmd.lower() == 'exit':
            print('Shutting down server...')
            running = False
            for c in clients:
                c.close()
            s.close()
            sys.exit(0)

threading.Thread(target=exit_listener, daemon=True).start()

while running:
    try:
        c, addr = s.accept()
        clients.append(c)
        client_count += 1
        client_name = f'Client {client_count}'
        client_names[c] = client_name
        threading.Thread(target=handle_client, args=(c, client_name)).start()
    except:
        break
