"""
Lab    : Socket Programming - UDP
Task   : 5. Create a simple chat server
Role   : Client

Sends chat messages and prints the server's replies. Typing "goodbye" is
sent to the server and ends the client.

Run    : python chat_client.py     (after the server is running)
"""
from socket import *

serverName = 'localhost'
serverPort = 1202

clientSocket = socket(AF_INET, SOCK_DGRAM)

while True:
    message = input('Enter your message: ')
    clientSocket.sendto(message.encode(), (serverName, serverPort))

    if message.lower() == 'goodbye':
        break

    reply, serverAddress = clientSocket.recvfrom(2048)

    print('Original Message:', message)
    print('Reply:', reply.decode())

clientSocket.close()