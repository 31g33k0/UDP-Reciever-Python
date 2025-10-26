import socket


def start_udp_receiver(host='0.0.0.0', port=12345):
    """
    Start a UDP server that listens for incoming messages.

    Args:
        host (str): Host IP to bind to. Default is '0.0.0.0' (all interfaces).
        port (int): Port number to listen on. Default is 12345.
    """
    # Create a UDP socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    # Bind the socket to the port
    server_address = (host, port)
    print(f'Starting UDP server on {host}:{port}')
    sock.bind(server_address)

    try:
        while True:
            print('\nWaiting to receive message...')
            # Receive data (buffer size is 4096 bytes)
            data, address = sock.recvfrom(4096)

            print(f'Received {len(data)} bytes from {address}:')
            try:
                # Try to decode as UTF-8 text
                text = data.decode('utf-8')
                print(f'Text: {text}')
            except UnicodeDecodeError:
                # If not UTF-8, show hex representation
                print(f'Binary data: {data.hex()}')

            # Optional: Send a response back to the client
            # sock.sendto(b'Message received', address)

    except KeyboardInterrupt:
        print('\nServer shutting down...')
    finally:
        sock.close()


if __name__ == '__main__':
    # You can modify these values as needed
    HOST = '0.0.0.0'  # Listen on all network interfaces
    PORT = 12345       # Port to listen on

    start_udp_receiver(HOST, PORT)
