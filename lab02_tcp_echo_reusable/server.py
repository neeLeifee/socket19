import socket

server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_sock.bind(('127.0.0.1', 9090))
server_sock.listen(5)
print("Сервер запущен, ожидание подключений...")

while True:
    try:
        client_sock, client_addr = server_sock.accept()
        print(f"Новый клиент: {client_addr}")
        data = client_sock.recv(1024)
        if data:
            print(f"Получено: {data.decode('utf-8')}")
            client_sock.send(data)
        client_sock.close()
        print(f"Клиент {client_addr} отключён")
    except KeyboardInterrupt:
        print("\nСервер остановлен.")
        break
    except Exception as e:
        print(f"Ошибка: {e}")
        client_sock.close()

server_sock.close()
