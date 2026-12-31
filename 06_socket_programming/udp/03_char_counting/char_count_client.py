"""
Lab    : Socket Programming - UDP
Task   : 3. Count the number of characters in the received message
Role   : Client

Sends messages in a loop and prints the character count the server returns.
Typing "exit" ends the client.

Run    : python char_count_client.py     (after the server is running)
"""
from socket import *

serverName = 'localhost'
serverPort = 1202

clientSocket = socket(AF_INET, SOCK_DGRAM)

while True:
    message = input('Enter your message: ')
    clientSocket.sendto(message.encode(), (serverName, serverPort))

    if message.lower() == 'exit':
        break

    modifiedMessage, serverAddress = clientSocket.recvfrom(2048)

    print('Original Message:', message)
    print('Message characters:', int(modifiedMessage.decode()))

clientSocket.close()