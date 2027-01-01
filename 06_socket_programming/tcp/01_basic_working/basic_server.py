"""
Lab    : Socket Programming - TCP
Task   : 1. Basic working
Role   : Server

Accepts one connection at a time, converts the received message to
uppercase, sends it back, and closes that connection. Runs until stopped
with Ctrl+C.

Run    : python basic_server.py     (start this FIRST)
"""
from socket import *

serverPort = 1201
serverSocket = socket(AF_INET, SOCK_STREAM)

serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print('The server is ready to receive')

while True:
    connectionSocket, Address = serverSocket.accept()
    print(f"Connection established with Address: {Address}")

    message = connectionSocket.recv(1024).decode()
    capitalizedMessage = message.upper()
    connectionSocket.send(capitalizedMessage.encode())

    connectionSocket.close()