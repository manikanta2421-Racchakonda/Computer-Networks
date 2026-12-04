# client.py - DNS-based client using TCP socket programming

import socket

SERVER_HOST = "127.0.0.1"   # IP address of the DNS server
SERVER_PORT = 5300          # Port number of the DNS server
BUFFER_SIZE = 1024          # Maximum number of bytes received at a time
TIMEOUT = 10                # Seconds to wait for the server


def query_dns_server(domain):
    # Send the domain name to the server and return the server's reply
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.settimeout(TIMEOUT)
    try:
        client_socket.connect((SERVER_HOST, SERVER_PORT))
        client_socket.sendall(domain.encode("utf-8"))
        reply = client_socket.recv(BUFFER_SIZE)
        return reply.decode("utf-8")
    finally:
        client_socket.close()


def main():
    print("=" * 50)
    print("      DNS CLIENT - Domain Name Resolver")
    print("=" * 50)

    while True:
        domain = input("\nEnter a domain name (or 'exit' to quit): ").strip()

        if domain.lower() == "exit":
            print("Client terminated.")
            break
        if not domain:
            print("Please enter a valid domain name.")
            continue

        try:
            reply = query_dns_server(domain)
            status, _, message = reply.partition(" ")
            if status == "OK":
                print(f"Domain Name : {domain}")
                print(f"IP Address  : {message}")
            else:
                print(f"Error       : {message}")
        except ConnectionRefusedError:
            print("Error: Cannot connect. Is server.py running?")
            break
        except socket.timeout:
            print("Error: The server did not respond in time.")
        except OSError as error:
            print(f"Network error: {error}")


if __name__ == "__main__":
    main()