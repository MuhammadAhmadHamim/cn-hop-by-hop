"""
Lab    : Socket Programming - TCP
Task   : 5. The client sends a mathematical expression and the server
            computes the result (calculator-like functionality)
Role   : Client

Sends arithmetic expressions in a loop and prints the results. Typing "exit"
ends the client.

Run    : python calculator_client.py     (after the server is running)
"""
from socket import *

serverName = 'localhost'
serverPort = 1207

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