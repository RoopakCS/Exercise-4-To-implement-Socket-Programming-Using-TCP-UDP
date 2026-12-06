import socket

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.sendto("Hello from UDP Client".encode(), ("127.0.0.1", 5001))
data, addr = client.recvfrom(1024)
print("Server:", data.decode())
client.close()
