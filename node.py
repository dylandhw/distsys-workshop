import socket, threading, json, sys


store = {}

# All nodes in the cluster (you can change ports here)
ALL_PORTS = [5000, 5001, 5002]

def replicate(key, value, peers):
    """Send PUT requests to all peer nodes."""
    for p in peers:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect(("localhost", p))
            s.send(json.dumps({"cmd": "PUT", "key": key, "value": value}).encode())
            s.close()
        except:
            pass  # Node might be down

def handle_client(conn, addr, peers):
    """Handle incoming GET and PUT requests."""
    try:
        data = json.loads(conn.recv(1024).decode())
        cmd, key, value = data.get("cmd"), data.get("key"), data.get("value")

        if cmd == "PUT":
            store[key] = value
            replicate(key, value, peers)
            response = {"status": "replicated"}
        elif cmd == "GET":
            response = {"value": store.get(key, "NOT FOUND")}
        else:
            response = {"error": "Invalid command"}

        conn.send(json.dumps(response).encode())
    except Exception as e:
        conn.send(json.dumps({"error": str(e)}).encode())
    finally:
        conn.close()

def start_server(port):
    """Start the node server."""
    peers = [p for p in ALL_PORTS if p != port]
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("localhost", port))
    s.listen(5)
    print(f"Node running on port {port}. Peers: {peers}")

    while True:
        conn, addr = s.accept()
        threading.Thread(target=handle_client, args=(conn, addr, peers)).start()

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python node.py <port>")
        sys.exit(1)
    port = int(sys.argv[1])
    start_server(port)
