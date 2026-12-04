"""
client.py - UDP Chat Client
Sends messages to the server and displays messages from other clients.
Run this file in as many terminals as you want clients.
"""

import socket
import threading

SERVER_IP = "127.0.0.1"
SERVER_PORT = 12345
BUFFER_SIZE = 4096


def receive_messages(sock):
    """Runs in a separate thread and prints messages from other clients."""
    while True:
        try:
            data, _ = sock.recvfrom(BUFFER_SIZE)
        except OSError:
            break   # socket closed
        print("\r" + data.decode("utf-8") + "\n> ", end="", flush=True)


def main():
    name = input("Enter your name: ").strip() or "Guest"
    server = (SERVER_IP, SERVER_PORT)

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    # Register with the server
    client_socket.sendto(f"JOIN|{name}".encode("utf-8"), server)

    # Start the receiving thread
    threading.Thread(target=receive_messages, args=(client_socket,), daemon=True).start()

    print("Chat started. Type 'exit' to leave.")
    try:
        while True:
            message = input("> ").strip()
            if not message:
                continue
            if message.lower() == "exit":
                break
            client_socket.sendto(f"MSG|{name}|{message}".encode("utf-8"), server)
    except (KeyboardInterrupt, EOFError):
        pass
    finally:
        client_socket.sendto(f"LEAVE|{name}".encode("utf-8"), server)
        client_socket.close()
        print("\n[CLIENT] You left the chat.")


if __name__ == "__main__":
    main()