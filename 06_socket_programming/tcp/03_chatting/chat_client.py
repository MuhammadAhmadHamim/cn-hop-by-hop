"""
Lab    : Socket Programming - TCP
Task   : 3. Create a simple chat server
Role   : Client

Sends chat messages and prints the server's replies. The chat ends when the
server says "Goodbye!", or earlier if the user types "exit".

Run    : python chat_client.py     (after the server is running)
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

    if modifiedMessage.decode() == 'Goodbye!':
        print('Server left the chat!')
        break

print('Socket closed!')
clientSocket.close()