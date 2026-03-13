import socket
import json
import random
import time

SERVER_IP = "127.0.0.1"
PORT = 9999

node_id = input("Enter Node ID: ")

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

while True:

    cpu = random.randint(10,100)
    memory = random.randint(10,100)
    disk = random.randint(10,100)

    message = {
        "node": node_id,
        "cpu": cpu,
        "memory": memory,
        "disk": disk
    }

    client.sendto(json.dumps(message).encode(), (SERVER_IP, PORT))

    print("Health metrics sent")

    time.sleep(5)