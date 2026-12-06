import socket

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(("127.0.0.1", 5001))
print("Waiting for message...")
data, addr = server.recvfrom(1024)
print("Client:", data.decode())
server.sendto("Hello from UDP Server".encode(), addr)
server.close()
