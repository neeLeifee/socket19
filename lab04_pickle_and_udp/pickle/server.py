import socket
import pickle

server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_sock.bind(('127.0.0.1', 9090))
server_sock.listen(5)
print("Pickle-сервер запущен на порту 9090")

while True:
    try:
        client_sock, addr = server_sock.accept()
        print(f"Подключение от {addr}")
        data = client_sock.recv(4096)
        if data:
            obj = pickle.loads(data)
            print(f"Получен объект: {obj}")
            obj['processed'] = True
            obj['server_time'] = '2026-03-05'
            client_sock.send(pickle.dumps(obj))
        client_sock.close()
    except KeyboardInterrupt:
        break
    except Exception as e:
        print(f"Ошибка: {e}")
        client_sock.close()
server_sock.close()
