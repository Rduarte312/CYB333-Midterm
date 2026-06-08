# server.py
# CYB333 Midterm - Part 1: Socket Connection
# A basic server that waits for a client, gets a message, and replies.

import socket

# The address and port the server will use.
HOST = "127.0.0.1"   # localhost = this computer only
PORT = 50555         # any free port above 1023

# Make a TCP socket.
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Allow the port to be reused right away if we restart the server.
# Without this, Windows can keep the port "in use" for a short time.
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

try:
    # Bind the socket to the address and start listening.
    server.bind((HOST, PORT))
    server.listen()
    print("Server is listening on", HOST, "port", PORT)

    # Wait here until a client connects.
    conn, addr = server.accept()
    print("Connected to client:", addr)

    # Receive the client's message (up to 1024 bytes).
    data = conn.recv(1024)
    print("Message from client:", data.decode())

    # Send a reply back to the client.
    reply = "Hello client, I got your message!"
    conn.send(reply.encode())
    print("Reply sent to client.")

    # Close the connection to this client.
    conn.close()

except Exception as error:
    # If anything goes wrong with the socket, show the error.
    print("Server error:", error)

finally:
    # Always close the server socket at the end.
    server.close()
    print("Server closed.")
