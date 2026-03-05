import socket
import json

def send_request(action, amount=None):
    req = {'action': action}
    if amount is not None:
        req['amount'] = amount
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('127.0.0.1', 9092))
    client.send(json.dumps(req).encode('utf-8'))
    resp_data = client.recv(4096)
    client.close()
    if resp_data:
        return json.loads(resp_data.decode('utf-8'))
    return None

print("Баланс:", send_request('balance'))
print("Пополнение 500:", send_request('deposit', 500))
print("Снятие 200:", send_request('withdraw', 200))
print("Попытка снятия 2000:", send_request('withdraw', 2000))
