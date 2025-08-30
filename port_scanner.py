import socket
from datetime import datetime

def scan_ports(target, start_port=1, end_port=100):
    print(f"\nStarting scan on: {target}")
    print(f"Port range: {start_port}-{end_port}")
    start_time = datetime.now()

    open_ports = []
    for port in range(start_port, end_port + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(0.5)
        result = sock.connect_ex((target, port))
        if result == 0:
            print(f"Port {port} is OPEN")
            open_ports.append(port)
        sock.close()

    end_time = datetime.now()
    print(f"\nScan completed in: {end_time - start_time}")
    return open_ports

if __name__ == "__main__":
    target = input("Enter target IP or domain: ")
    scan_ports(target, 1, 100)
