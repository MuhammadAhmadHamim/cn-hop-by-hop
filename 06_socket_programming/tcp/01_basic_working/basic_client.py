"""
Lab    : Socket Programming - TCP
Task   : 1. Basic working
Role   : Client

Connects to the server, sends one message (converted to lowercase), and
prints the uppercase reply.

Run    : python basic_client.py     (after the server is running)
"""
from socket import *

serverName = 'localhost'
serverPort = 1201

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

message = input('Enter your message:').lower()
clientSocket.send(message.encode())

modifiedMessage = clientSocket.recv(1024)
print('From server:', modifiedMessage.decode())

clientSocket.close()