"""
Lab    : Socket Programming - TCP
Task   : 4. Receive a full sentence and calculate the total number of words
            and the total number of vowels
Role   : Client

Sends sentences in a loop and prints the word and vowel counts the server
returns. Typing "exit" ends the client.

Run    : python word_vowel_client.py     (after the server is running)
"""
from socket import *

serverName = 'localhost'
serverPort = 1207

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName, serverPort))

while True:
    message = input('Enter your message:').lower()
    clientSocket.send(message.encode())

    if message == 'exit':
        break

    modifiedMessage = clientSocket.recv(1024)
    print('From server:', modifiedMessage.decode())

print('Socket closed!')
clientSocket.close()