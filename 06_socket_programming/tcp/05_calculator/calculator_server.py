"""
Lab    : Socket Programming - TCP
Task   : 5. The client sends a mathematical expression and the server
            computes the result (calculator-like functionality)
Role   : Server

Receives an arithmetic expression such as "12 * (3 + 4)", evaluates it, and
sends the result back. Supports + - * / // % and parentheses. Invalid input
gets an error message instead of crashing the server. Shuts down when the
client sends "exit".

The expression is parsed with the ast module and only arithmetic is allowed.
Using eval() here would let any client run arbitrary Python on this machine.

Run    : python calculator_server.py     (start this FIRST)
"""
import ast
import operator
from socket import *

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate(expression):
    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
            return OPERATORS[type(node.op)](walk(node.left), walk(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
            return OPERATORS[type(node.op)](walk(node.operand))
        raise ValueError('Unsupported expression')

    return walk(ast.parse(expression, mode='eval'))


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

    try:
        modifiedMessage = f"{calculate(message)}"
    except (SyntaxError, ValueError, ZeroDivisionError):
        modifiedMessage = 'Error: invalid expression'

    connectionSocket.send(modifiedMessage.encode())

print('Socket closed!')
connectionSocket.close()
serverSocket.close()