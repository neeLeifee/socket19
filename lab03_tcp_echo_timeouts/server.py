import socket
import time

server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_sock.bind(('127.0.0.1', 9090))
server_sock.listen(5)
server_sock.settimeout(5)
print("Сервер с таймаутом 5 секунд запущен. Для выхода Ctrl+C")

try:
    while True:
        try:
            client_sock, client_addr = server_sock.accept()
            print(f"Клиент {client_addr} подключился")
            client_sock.settimeout(3)
            try:
                data = client_sock.recv(1024)
                if data:
                    print(f"Получено: {data.decode()}")
                    client_sock.send(data)
                else:
                    print("Клиент закрыл соединение")
            except socket.timeout:
                print("Таймаут при получении данных от клиента")
            finally:
                client_sock.close()
        except socket.timeout:
            print("Таймаут accept() — никто не подключился за 5 секунд, продолжаем слушать...")
        except KeyboardInterrupt:
            break
except KeyboardInterrupt:
    print("\nСервер остановлен.")
finally:
    server_sock.close()
