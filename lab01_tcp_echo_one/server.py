import socket

server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_sock.bind(('127.0.0.1', 9090))
server_sock.listen(1)
print("Сервер запущен на 127.0.0.1:9090, ожидание подключения...")

client_sock, client_addr = server_sock.accept()
print(f"Подключился клиент {client_addr}")

data = client_sock.recv(1024)
print(f"Получено: {data.decode('utf-8')}")

client_sock.send(data)

client_sock.close()
server_sock.close()
print("Сервер завершил работу.")
