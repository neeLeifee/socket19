import socket

udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
udp_sock.bind(('127.0.0.1', 9091))
print("UDP-сервер слушает порт 9091")

while True:
    try:
        data, addr = udp_sock.recvfrom(1024)
        print(f"Получено {len(data)} байт от {addr}: {data.decode()}")
        udp_sock.sendto(data, addr)
    except KeyboardInterrupt:
        break
udp_sock.close()
