# client.py
# CYB333 Midterm - Part 1: Socket Connection
# A basic client that connects to the server, sends a message, and gets a reply.

import socket

# Must match the server's address and port.
HOST = "127.0.0.1"
PORT = 50555

# Make a TCP socket.
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    # Connect to the server.
    client.connect((HOST, PORT))
    print("Connected to the server.")

    # Send a message to the server.
    message = "Hello from the client!"
    client.send(message.encode())
    print("Message sent:", message)

    # Wait for the server's reply and print it.
    data = client.recv(1024)
    print("Reply from server:", data.decode())

except ConnectionRefusedError:
    # This happens when the server is not running.
    print("Could not connect. Is the server running?")

except Exception as error:
    # Any other socket problem.
    print("Client error:", error)

finally:
    # Close the connection.
    client.close()
    print("Client closed.")
