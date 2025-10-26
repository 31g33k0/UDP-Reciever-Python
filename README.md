# UDP Receiver in Python

A simple UDP server implementation in Python that listens for incoming UDP packets and logs them to the console.

## Features
- Listens for UDP packets on a configurable host and port
- Handles both text and binary data
- Displays sender's address and port
- Graceful shutdown on keyboard interrupt (Ctrl+C)

## Requirements
- Python 3.6 or higher

## Usage

1. Run the UDP receiver:
   ```bash
   python3 udp_receiver.py
   ```
   By default, it will listen on all network interfaces (`0.0.0.0`) on port `12345`.

2. To specify a custom host and port:
   ```bash
   python3 udp_receiver.py --host 127.0.0.1 --port 12345
   ```

3. Send a test message using `netcat` (from another terminal):
   ```bash
   echo "Hello, UDP!" | nc -u 127.0.0.1 12345
   ```
   Or for binary data:
   ```bash
   echo -n -e '\x01\x02\x03\x04' | nc -u 127.0.0.1 12345
   ```

## Configuration
You can modify the default host and port by editing the `HOST` and `PORT` variables at the bottom of `udp_receiver.py`.

## License
no license
