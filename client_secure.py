# ===== client_secure.py =====
import socket
import json
import hashlib
import os

STATS_FILE = "player_stats_secure.json"

# Create file if needed
if not os.path.exists(STATS_FILE):
    with open(STATS_FILE, "w") as f:
        json.dump({"health": 100, "damage": 10}, f, indent=4)

with open(STATS_FILE, "r") as f:
    local_stats = json.load(f)

print("[SECURE CLIENT] Loaded local stats:", local_stats)

# Hash stats to prove integrity
stats_hash = hashlib.sha256(json.dumps(local_stats).encode()).hexdigest()

HOST = "127.0.0.1"
PORT = 5001

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))

# Send stats and hash
packet = {
    "stats": local_stats,
    "hash": stats_hash,
}

s.send(json.dumps(packet).encode())
result = s.recv(1024).decode()

print("[SECURE CLIENT] Server response:", result)

s.close()
