import socket 
#1. Creazione della socket 
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#2. binding -> associare la socket all'IP e alla porta
local_host = '127.0.0.1'
local_port = 8001
s.bind ((local_host, local_port))
print(f'Socket creata e associata a {local_host}:{local_port}')

#3. Ascolto (listen)
s.listen (10)
print('socket in ascolto')

#4. Accettare la connessione
print('Attesa...')
conn, addr = s.accept()
ip_remote = addr[0]
port_remote = str(addr[1])
print(f'Connessione da {ip_remote}:{port_remote}')

#5. Ricezione del messaggio 
while True:
    msg = conn.recv(4096).strip()
    msg= msg.decode().strip()      
    if msg == 'exit':
        break
    print(msg)
    risposta = input("server >> ")
    conn.sendall(risposta.encode())
    if risposta == "exit": 
        break
conn.close()
s.close()