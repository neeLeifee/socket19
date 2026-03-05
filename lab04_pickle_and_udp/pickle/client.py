import socket
import pickle

client_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_sock.connect(('127.0.0.1', 9090))

data_obj = {'name': 'test', 'value': 42, 'active': True}
print(f"Отправляем объект: {data_obj}")

client_sock.send(pickle.dumps(data_obj))

response = client_sock.recv(4096)
if response:
    modified_obj = pickle.loads(response)
    print(f"Получен модифицированный объект: {modified_obj}")
client_sock.close()
