import socket
import json

HOST = "0.0.0.0"
PORT = 9999

CPU_THRESHOLD = 80
MEM_THRESHOLD = 80
DISK_THRESHOLD = 90

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

print("Monitoring Server Started...")

nodes = {}

while True:
    data, addr = server.recvfrom(1024)
    
    message = json.loads(data.decode())

    node_id = message["node"]
    cpu = message["cpu"]
    memory = message["memory"]
    disk = message["disk"]

    nodes[node_id] = message

    print(f"\nNode {node_id} Report")
    print(f"CPU: {cpu}%  Memory: {memory}%  Disk: {disk}%")

    if cpu > CPU_THRESHOLD:
        print(f"ALERT: Node {node_id} CPU usage HIGH")

    if memory > MEM_THRESHOLD:
        print(f"ALERT: Node {node_id} MEMORY usage HIGH")

    if disk > DISK_THRESHOLD:
        print(f"ALERT: Node {node_id} DISK usage HIGH")