import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(("0.0.0.0", 5000))
s.listen()
print("Servidor aguardando a porta 5000...")

conn, addr = s.accept()
msg = conn.recv(1024).decode()
print(addr, "disse:", msg)

conn.sendall("OK;RECIBIDO".encode())
conn.close()
s.close()