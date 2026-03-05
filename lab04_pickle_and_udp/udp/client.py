import socket

udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
message = "UDP echo test"
udp_sock.sendto(message.encode(), ('127.0.0.1', 9091))
print(f"Отправлено UDP: {message}")

udp_sock.settimeout(2)
try:
    data, addr = udp_sock.recvfrom(1024)
    print(f"Получен ответ: {data.decode()} от {addr}")
except socket.timeout:
    print("Таймаут — ответ не получен")
udp_sock.close()
