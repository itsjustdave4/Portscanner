import socket
from datetime import datetime
import sys

# Define target and port range
target = "TAGET_HERE"
start_port = 1
end_port = 1024

# print summary
print(f"Scanning {target} from port {start_port} to {end_port}")
print(f"Started at: {datetime.now()}\n")

# try to resolve hostname to IP
try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("Hostname could not be resolved.")
    sys.exit()

# scan through ports
try:
    for port in range(start_port, end_port + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        result = s.connect_ex((target_ip, port))
        
        if result == 0:
            try:
                service = socket.getservbyport(port)
            except:
                service = "unknown"
            print(f"[OPEN] port {port} ({service})")
            with open("port_scan.txt", "a") as f:
                f.write(f"[OPEN] port {port} ({service})\n")

        s.close()

except KeyboardInterrupt:
    print("\n ---User interrupt---")
    sys.exit()

print(f"\n\nScan completed at: {datetime.now()}")