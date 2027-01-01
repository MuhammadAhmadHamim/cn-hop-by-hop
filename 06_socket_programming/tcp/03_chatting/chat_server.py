"""
Lab    : Socket Programming - TCP
Task   : 3. Create a simple chat server
Role   : Server

Answers five client messages with a fixed sequence of replies, the last one
being "Goodbye!", then closes the connection. The client can also end the
chat early by sending "exit".

Run    : python chat_server.py     (start this FIRST)
"""
from socket import *

serverPort = 1204
serverSocket = socket(AF_INET, SOCK_STREAM)

serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print('The server is ready to receive')

connectionSocket, Address = serverSocket.accept()
print(f"Connection established with Address: {Address}")

replies = [
    'Hello',
    "I'm fine. What about you?",
    "How's the working going?",
    "Mine is good too",
    "Goodbye!"
]

for i in range(5):
    message = connectionSocket.recv(1024).decode()

    if not message or message == 'exit':
        break

    reply = replies[i]
    connectionSocket.send(reply.encode())

print('Socket closed!')
connectionSocket.close()
serverSocket.close()