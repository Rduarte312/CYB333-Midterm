# port_scanner.py
# CYB333 Midterm - Part 2: Port Scanner
# A basic scanner that checks a range of ports on a target host.
#
# LEGAL NOTE: Only scan systems you are allowed to scan.
# For this assignment that means 127.0.0.1 (localhost) and scanme.nmap.org.

import socket
import time
from datetime import datetime

# Ask the user for the target and the port range.
target = input("Enter target host (127.0.0.1 or scanme.nmap.org): ")
start_port = int(input("Enter starting port: "))
end_port = int(input("Enter ending port: "))

# Print the start time so the screenshot can be verified.
print("Scan started at:", datetime.now())
print("Scanning", target, "from port", start_port, "to", end_port)

# Go through each port in the range and test it.
for port in range(start_port, end_port + 1):

    # Make a new socket for this port.
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)   # wait at most 1 second per port

    # connect_ex returns 0 if the port is open.
    result = s.connect_ex((target, port))

    if result == 0:
        print("Port", port, "is OPEN")
    else:
        print("Port", port, "is closed")

    s.close()
    time.sleep(0.05)   # small delay so we are not too aggressive

print("Scan finished at:", datetime.now())
