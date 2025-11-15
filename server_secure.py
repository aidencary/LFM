# ===== server_secure.py =====
# Updated to allow multiple client connections

import socket
import json
import hashlib

# Server authoritative stats
SERVER_STATS = {"health": 100, "damage": 10}

# Generate expected hash using SHA-256
expected_hash = hashlib.sha256(json.dumps(SERVER_STATS).encode()).hexdigest()

HOST = "127.0.0.1"
PORT = 5001

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((HOST, PORT))
s.listen(5)

print("[SECURE SERVER] Waiting for connections...")

while True:
    conn, addr = s.accept()
    print(f"[SECURE SERVER] Connected to {addr}")

    raw = conn.recv(2048).decode()
    if not raw:
        conn.close()
        continue

    data = json.loads(raw)
    client_stats = data.get("stats", {})
    client_hash = data.get("hash", "")

    print("[SECURE SERVER] Client sent stats:", client_stats)
    print("[SECURE SERVER] Client sent hash:", client_hash)

    # Check integrity
    if client_hash != expected_hash:
        print("[SECURE SERVER] CHEATING DETECTED! Tampered stats.")
        conn.send("CHEATING DETECTED".encode())
    else:
        print("[SECURE SERVER] Stats verified successfully.")
        conn.send("OK".encode())

    conn.close()
