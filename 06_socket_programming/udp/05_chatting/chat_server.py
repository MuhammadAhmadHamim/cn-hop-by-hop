"""
Lab    : Socket Programming - UDP
Task   : 5. Create a simple chat server
Role   : Server

Answers the client with four fixed replies, one per message, then shuts down
when the fifth message arrives.

Run    : python chat_server.py     (start this FIRST)
"""
from socket import *

serverPort = 1202
serverSocket = socket(AF_INET, SOCK_DGRAM)

serverSocket.bind(('', serverPort))
print('Server is ready!')

replies = [
    'Hello',
    "I'm fine. What about you?",
    "That's great, How's the work going?",
    "That's great. Goodbye!"
]

counter = 0

while True:
    message, clientAddress = serverSocket.recvfrom(2048)

    if counter == 4:
        break

    reply = replies[counter]
    counter += 1

    print('Client:', clientAddress)
    print('Message:', message.decode())

    serverSocket.sendto(reply.encode(), clientAddress)

print('Server is shutting down!')
serverSocket.close()