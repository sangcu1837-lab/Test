import socket
import time

# Server của bạn
target_ip = "138.201.48.55"
target_port = 27314

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

for i in range(20):
    msg = f"Test packet {i}".encode()
    sock.sendto(msg, (target_ip, target_port))
    print(f"Sent: {msg}")
    time.sleep(0.5)

sock.close()
print("Done.")