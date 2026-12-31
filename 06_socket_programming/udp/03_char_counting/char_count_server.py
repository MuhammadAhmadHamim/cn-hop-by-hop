"""
Lab    : Socket Programming - UDP
Task   : 3. Count the number of characters in the received message
Role   : Server

Replies with the number of characters in each received message. Shuts down
when the client sends "exit".

Run    : python char_count_server.py     (start this FIRST)
"""
from socket import *

serverPort = 1202
serverSocket = socket(AF_INET, SOCK_DGRAM)

serverSocket.bind(('', serverPort))
print('Server is ready!')

while True:
    message, clientAddress = serverSocket.recvfrom(2048)
    messageCharacters = str(len(message.decode()))

    if message.decode().lower() == 'exit':
        break

    serverSocket.sendto(messageCharacters.encode(), clientAddress)

print('Server is shutting down!')
serverSocket.close()