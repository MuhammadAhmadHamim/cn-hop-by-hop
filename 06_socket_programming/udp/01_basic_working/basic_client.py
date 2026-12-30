"""
Lab    : Socket Programming - UDP
Task   : 1. Basic working
Role   : Client

Sends one lowercase message to the server and prints the uppercase reply.

Run    : python basic_client.py     (after the server is running)
"""
from socket import *

serverName = 'localhost'
serverPort = 1202

clientSocket = socket(AF_INET, SOCK_DGRAM)

message = input('Enter your message (lowercase): ')
clientSocket.sendto(message.encode(), (serverName, serverPort))

modifiedMessage, serverAddress = clientSocket.recvfrom(2048)

print('Original Message:', message)
print('Modified Message:', modifiedMessage.decode())

clientSocket.close()