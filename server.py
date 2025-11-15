# ===== server.py =====
# Updated to allow multiple client connections
import socket
import json

HOST = "127.0.0.1"
PORT = 5000

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST, PORT))
s.listen(5)
print("[SERVER] Waiting for connections...")

while True:
    conn, addr = s.accept()
    print(f"[SERVER] Connected to {addr}")

    raw = conn.recv(1024).decode()
    if not raw:
        conn.close()
        continue

    client_stats = json.loads(raw)
    print("[SERVER] Client sent stats:", client_stats)
    
    conn.close()