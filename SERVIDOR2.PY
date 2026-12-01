livros = {
    "978-85-123": "DISPONIVEL",
    "978-85-456": "INDISPONIVEL",
}

conn, addr = s.accept()
partes = conn.recv(1024).decode().strip().slit(";")

if partes[0] == "CONSULTAR":
    status = livros.get(partes[1])
    if status:
        resposta = "OK;" + status
    else:
        resposta = "ERRO;LIVRO_INEXISTENTE"
else:
    resposta = "ERRO;LIVRO_INVALIDO"
conn.sendall(resposta.encode())