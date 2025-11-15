# ===== client.py =====
import socket
import json
import os

# Local stats file (can be manually modified to cheat)
STATS_FILE = "player_stats.json"

# Create file if it doesn't exist
if not os.path.exists(STATS_FILE):
    with open(STATS_FILE, "w") as f:
        json.dump({"health": 100, "damage": 10}, f, indent=4)

# Read local stats (possibly tampered)
with open(STATS_FILE, "r") as f:
    local_stats = json.load(f)

print("[CLIENT] Loaded local stats:", local_stats)

HOST = "127.0.0.1"
PORT = 5000

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))

# Send stats to server
s.send(json.dumps(local_stats).encode())
result = s.recv(1024).decode()
print("[CLIENT] Server response:", result)

s.close()