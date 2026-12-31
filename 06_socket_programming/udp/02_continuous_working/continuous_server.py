"""
Lab    : Socket Programming - UDP
Task   : 2. Send messages continuously until the user types "exit"
Role   : Server

Keeps converting messages to uppercase and replying. Shuts down when the
client sends "exit".

Run    : python continuous_server.py     (start this FIRST)
"""
from socket import *

serverPort = 1202
serverSocket = socket(AF_INET, SOCK_DGRAM)

serverSocket.bind(('', serverPort))
print('Server is ready!')

while True:
    message, clientAddress = serverSocket.recvfrom(2048)
    modifiedMessage = message.decode().upper()

    if modifiedMessage == 'EXIT':
        break

    serverSocket.sendto(modifiedMessage.encode(), clientAddress)

print('Server is shutting down!')
serverSocket.close()