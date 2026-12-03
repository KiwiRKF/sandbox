import socket

#1. Creazione della socket 
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM )

#2. Connessione al server remoto
remote_ip = '127.0.0.1'
remote_port = 8001
s.connect((remote_ip, remote_port))

while True:

    #3. Invio messaggio
    msg= input('>> ').strip()
    s.sendall(msg.encode())
    if msg == 'exit':
        break
    risposta = s.recv(4096).decode().strip()
    print("Server", risposta)   
    if risposta == 'exit':
        break 
s.close()
