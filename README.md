# CYB333 Midterm

This repo has my two Python programs for the CYB333 Security Automation midterm (June 2026). The first part is a basic client and server that talk to each other over a socket. The second part is a simple port scanner that checks a range of ports on a host.

Everything is written with the Python standard library, so there is nothing extra to install.

## Files

- `server_v2.py` - the server. It waits for one client, reads the message, and sends a reply back.
- `client_v2.py` - the client. It connects to the server, sends a message, and prints the reply.
- `Midterm_port_scanner.py` - the port scanner. It asks for a host and a port range and tells you which ports are open or closed.

## How to run the socket programs

You need two terminals open in the same folder.

Start the server first:

```
python server_v2.py
```

It should print that it is listening on 127.0.0.1 port 50555.

Then in the second terminal run the client:

```
python client_v2.py
```

The client connects, sends "Hello from the client!", and the server sends a reply back. The server only handles one client and then stops, so if you want to run it again just start the server again.

If you run the client when the server is not running, it prints "Could not connect. Is the server running?" instead of crashing.

## How to run the port scanner

```
python Midterm_port_scanner.py
```

It will ask three questions:

- the target host
- the starting port
- the ending port

Example: I scanned 127.0.0.1 from port 50550 to 50560 while the server was running, and it found port 50555 open and the rest closed. I also scanned [scanme.nmap.org](http://scanme.nmap.org) from port 20 to 25 and it found port 22 (SSH) open. It prints a timestamp at the start and end of the scan.

Only scan things you are allowed to scan. For this assignment that means 127.0.0.1 (your own computer) and [scanme.nmap.org](http://scanme.nmap.org), which Nmap provides for practice.

## A problem I ran into

When I first ran the server I kept getting WinError 10048, which means the port was already in use. The port does not get freed right away when the program closes, so restarting the server too fast caused the error. I fixed it two ways. I changed the port to 50555, and I added this line to the server so the port can be reused right away:

```python
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
```

After that I could stop and start the server without the error.

## Notes

These are basic scripts for a class assignment. The point was to learn how sockets connect and how a simple scanner checks ports, not to build a finished tool.

Author: QuadFather
