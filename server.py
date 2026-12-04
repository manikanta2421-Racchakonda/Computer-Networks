# server.py - DNS-based server using TCP socket programming

import socket

HOST = "127.0.0.1"      # Loopback address (server runs on the local machine)
PORT = 5300             # Port number on which the DNS server listens
BUFFER_SIZE = 1024      # Maximum number of bytes received at a time


def resolve_domain(domain):
    # Resolve a domain name and build the reply: "OK <ip>" or "ERROR <message>"
    if not domain:
        return "ERROR Empty domain name received."
    try:
        ip_address = socket.gethostbyname(domain)
        return "OK " + ip_address
    except socket.gaierror:
        return f"ERROR Could not resolve '{domain}'."
    except UnicodeError:
        return f"ERROR '{domain}' is not a valid host name."


def handle_client(client_socket, client_address):
    # Receive one query from the client, resolve it and send the reply
    print(f"[SERVER] Connection received from {client_address}")
    try:
        data = client_socket.recv(BUFFER_SIZE)
        if not data:
            print("[SERVER] Client sent no data.")
            return

        domain = data.decode("utf-8", errors="replace").strip()
        print(f"[SERVER] Query received : {domain}")

        reply = resolve_domain(domain)
        client_socket.sendall(reply.encode("utf-8"))
        print(f"[SERVER] Response sent  : {reply}")
    except OSError as error:
        print(f"[SERVER] Communication error: {error}")
    finally:
        client_socket.close()


def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    server_socket.settimeout(1.0)   # lets Ctrl+C work even on Windows

    print(f"[SERVER] DNS server started on {HOST}:{PORT}")
    print("[SERVER] Waiting for client requests... (Press Ctrl+C to stop)")

    try:
        while True:
            try:
                client_socket, client_address = server_socket.accept()
            except socket.timeout:
                continue
            client_socket.settimeout(10)
            handle_client(client_socket, client_address)
    except KeyboardInterrupt:
        print("\n[SERVER] Server stopped by the user.")
    finally:
        server_socket.close()


if __name__ == "__main__":
    try:
        start_server()
    except OSError as error:
        print(f"[SERVER] Could not start the server: {error}")