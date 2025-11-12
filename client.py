# client.py
import socket, json

def send_request(port, cmd, key, value=None):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("localhost", port))
    s.send(json.dumps({"cmd": cmd, "key": key, "value": value}).encode())
    response = json.loads(s.recv(1024).decode())
    s.close()
    return response

if __name__ == "__main__":
    while True:
        cmd_input = input("Enter command (PUT key value / GET key / exit): ").strip()
        if cmd_input.lower() == "exit":
            break

        parts = cmd_input.split()
        if len(parts) < 2:
            print("Invalid command")
            continue

        cmd = parts[0].upper()
        key = parts[1]
        value = parts[2] if len(parts) > 2 else None

        port = int(input("Enter node port (5000, 5001, 5002): "))
        response = send_request(port, cmd, key, value)
        print("Response:", response)
