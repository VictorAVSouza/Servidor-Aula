import socket
IP_SERVIDOR = "127.0.0.1"

c = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
c.connect((IP_SERVIDOR, 5000))

c.sendall("CONSULTAR;978-85-123".encode())
resposta = c.recv(1024).decode()
print("Servidor respodeu:", resposta)

c.close()