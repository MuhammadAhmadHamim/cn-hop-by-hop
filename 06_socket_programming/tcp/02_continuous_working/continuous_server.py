"""
Lab    : Socket Programming - TCP
Task   : 2. Send messages continuously until the user types "exit"
Role   : Server

Accepts a single connection and keeps replying in uppercase over it until
the client sends "exit".

Run    : python continuous_server.py     (start this FIRST)
"""
from socket import *

serverPort = 1204
serverSocket = socket(AF_INET, SOCK_STREAM)

serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print('The server is ready to receive')

connectionSocket, Address = serverSocket.accept()
print(f"Connection established with Address: {Address}")

while True:
    message = connectionSocket.recv(1024).decode()

    if not message or message == 'exit':
        break

    capitalizedMessage = message.upper()
    connectionSocket.send(capitalizedMessage.encode())

print('Socket closed!')
connectionSocket.close()
serverSocket.close()