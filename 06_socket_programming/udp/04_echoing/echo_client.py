"""
Lab    : Socket Programming - UDP
Task   : 4. Create an echo server
Role   : Client

Sends messages in a loop and prints each reply. Typing "exit" ends the client.

Run    : python echo_client.py     (after the server is running)
"""
from socket import *

serverName = 'localhost'
serverPort = 1202

clientSocket = socket(AF_INET, SOCK_DGRAM)

while True:
    message = input('Enter your message (lowercase): ')
    clientSocket.sendto(message.encode(), (serverName, serverPort))

    if message.lower() == 'exit':
        break

    modifiedMessage, serverAddress = clientSocket.recvfrom(2048)

    print('Original Message:', message)
    print('Modified Message:', modifiedMessage.decode())

clientSocket.close()