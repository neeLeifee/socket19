import socket
import json

balance = 1000.0

def handle_request(request_json):
    global balance
    try:
        req = json.loads(request_json)
        action = req.get('action')
        if action == 'balance':
            return {'status': 'ok', 'balance': balance}
        elif action == 'deposit':
            amount = req.get('amount', 0)
            if amount > 0:
                balance += amount
                return {'status': 'ok', 'balance': balance}
            else:
                return {'status': 'error', 'message': 'Amount must be positive'}
        elif action == 'withdraw':
            amount = req.get('amount', 0)
            if 0 < amount <= balance:
                balance -= amount
                return {'status': 'ok', 'balance': balance}
            elif amount > balance:
                return {'status': 'error', 'message': 'Insufficient funds'}
            else:
                return {'status': 'error', 'message': 'Invalid amount'}
        else:
            return {'status': 'error', 'message': 'Unknown action'}
    except json.JSONDecodeError:
        return {'status': 'error', 'message': 'Invalid JSON'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_sock.bind(('127.0.0.1', 9092))
server_sock.listen(5)
print("Банковский JSON-сервер запущен на порту 9092")

while True:
    try:
        client_sock, addr = server_sock.accept()
        print(f"Клиент {addr}")
        data = client_sock.recv(4096)
        if data:
            response = handle_request(data.decode('utf-8'))
            client_sock.send(json.dumps(response).encode('utf-8'))
        client_sock.close()
    except KeyboardInterrupt:
        break
    except Exception as e:
        print(f"Ошибка: {e}")
        client_sock.close()
server_sock.close()
