"""
Lab    : Socket Programming - UDP
Task   : 2. Send messages continuously until the user types "exit"
Role   : Client

Sends messages in a loop and prints each uppercase reply. Typing "exit" is
sent to the server and ends the client.

Run    : python continuous_client.py     (after the server is running)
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