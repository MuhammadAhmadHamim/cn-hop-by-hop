"""
Lab    : Socket Programming - UDP
Task   : 4. Create an echo server
Role   : Server

Replies to each message in uppercase and logs the client address and the
message it received. Shuts down when the client sends "exit".

Run    : python echo_server.py     (start this FIRST)
"""
from socket import *

serverPort = 1202
serverSocket = socket(AF_INET, SOCK_DGRAM)

serverSocket.bind(('', serverPort))
print('Server is ready!')

while True:
    message, clientAddress = serverSocket.recvfrom(2048)
    modifiedMessage = message.decode().upper()

    print('Client:', clientAddress)
    print('Message:', message.decode())

    if modifiedMessage == 'EXIT':
        break

    serverSocket.sendto(modifiedMessage.encode(), clientAddress)

print('Server is shutting down!')
serverSocket.close()