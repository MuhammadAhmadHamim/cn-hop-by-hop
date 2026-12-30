"""
Lab    : Socket Programming - UDP
Task   : 1. Basic working
Role   : Server

Receives a datagram, converts it to uppercase, and sends it back to the
sender. Runs until stopped with Ctrl+C.

Run    : python basic_server.py     (start this FIRST)
"""
from socket import *

serverPort = 1202
serverSocket = socket(AF_INET, SOCK_DGRAM)

serverSocket.bind(('', serverPort))
print('Server is ready!')

while True:
    message, clientAddress = serverSocket.recvfrom(2048)
    modifiedMessage = message.decode().upper()
    serverSocket.sendto(modifiedMessage.encode(), clientAddress)