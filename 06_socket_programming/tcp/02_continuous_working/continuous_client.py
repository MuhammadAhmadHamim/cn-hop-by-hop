"""
Lab    : Socket Programming - TCP
Task   : 2. Send messages continuously until the user types "exit"
Role   : Client

Keeps one connection open and sends messages in a loop. Typing "exit" is
sent to the server and ends the client.

Run    : python continuous_client.py     (after the server is running)
"""
from socket import *

serverName = 'localhost'
serverPort = 1204

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

while True:
    message = input('Enter your message:').lower()
    clientSocket.send(message.encode())

    if message == 'exit':
        break

    modifiedMessage = clientSocket.recv(1024)
    print('From server:', modifiedMessage.decode())

print('Socket closed!')
clientSocket.close()