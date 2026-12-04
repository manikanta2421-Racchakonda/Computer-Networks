"""
server.py - UDP Chat Relay Server
Relays each message to all other connected clients.
Messages are NOT displayed on the server terminal.
"""

import socket

SERVER_IP = "127.0.0.1"
SERVER_PORT = 12345
BUFFER_SIZE = 4096


def main():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    server_socket.bind((SERVER_IP, SERVER_PORT))
    print(f"[SERVER] Running on {SERVER_IP}:{SERVER_PORT} (Ctrl+C to stop)")

    clients = set()   # addresses of all connected clients

    try:
        while True:
            try:
                data, addr = server_socket.recvfrom(BUFFER_SIZE)
            except ConnectionResetError:
                continue   # Windows: a client closed its socket; ignore

            # Message format: JOIN|name   MSG|name|text   LEAVE|name
            parts = data.decode("utf-8").split("|", 2)
            kind = parts[0]

            if kind == "JOIN" and len(parts) >= 2:
                clients.add(addr)
                text = f"*** {parts[1]} joined the chat ***"
            elif kind == "MSG" and len(parts) == 3:
                clients.add(addr)
                text = f"{parts[1]}: {parts[2]}"
            elif kind == "LEAVE" and len(parts) >= 2:
                clients.discard(addr)
                text = f"*** {parts[1]} left the chat ***"
            else:
                continue

            # Relay to every client except the sender
            for client in clients:
                if client != addr:
                    try:
                        server_socket.sendto(text.encode("utf-8"), client)
                    except OSError:
                        pass

    except KeyboardInterrupt:
        print("\n[SERVER] Stopped.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    main()