import socket
import time

client_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_sock.connect(('127.0.0.1', 9090))

message = "Hello with timeout"
client_sock.send(message.encode('utf-8'))
print(f"Отправлено: {message}")

response = client_sock.recv(1024)
print(f"Получено от сервера: {response.decode('utf-8')}")

client_sock.close()
