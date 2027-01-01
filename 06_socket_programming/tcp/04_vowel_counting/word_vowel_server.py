"""
Lab    : Socket Programming - TCP
Task   : 4. Receive a full sentence and calculate the total number of words
            and the total number of vowels
Role   : Server

Receives a sentence and replies with the sentence, its word count, and its
vowel count. The client sends messages in lowercase, so only lowercase
vowels are counted. Shuts down when the client sends "exit".

Run    : python word_vowel_server.py     (start this FIRST)
"""
from socket import *


def vowel_counter(s):
    vowels = 'aeiou'
    counter = 0
    for ch in s:
        if ch in vowels:
            counter = counter + 1
    return counter


serverPort = 1207
serverSocket = socket(AF_INET, SOCK_STREAM)

serverSocket.bind(('', serverPort))
serverSocket.listen(1)
print('The server is ready to receive')

connectionSocket, Address = serverSocket.accept()
print(f"Connection established with Address: {Address}")

while True:
    message = connectionSocket.recv(1024).decode()

    if not message or message == 'exit':
        break

    modifiedMessage = f"{message} | Total words: {len(message.split())} | Total vowels: {vowel_counter(message)}"
    connectionSocket.send(modifiedMessage.encode())

print('Socket closed!')
connectionSocket.close()
serverSocket.close()