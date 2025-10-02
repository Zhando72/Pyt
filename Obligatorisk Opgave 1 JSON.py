from socket import *
import json
import threading
import random
req = str("")
serverport = 1337
serverSocket = socket(AF_INET, SOCK_STREAM)

serverSocket.bind(("",serverport))
serverSocket.listen(1)

print("The server is ready")
    
def helpService(socket):
    connectionSocket.send('{"message" : "List of commands:\nHelp  -  This\nRandom - Gives a random number given two inputs\nAdd - Adds two numbers together\nSubtract - Subtracts one number from another\nExit  -  Exits the program\n\n"}'.encode())
        
def randomService(socket, num1, num2):
    result = random.randint(num1,num2)
    connectionSocket.send(f'{"result":{result}}'.encode())

def sumService(socket, num1, num2):
    result = num1 + num2
    connectionSocket.send(f'{"result":{result}}'.encode())
    
def dissumService(socket, num1, num2):
    result = num1 - num2
    connectionSocket.send(f'{"result":{result}}'.encode())


def contService(socket):
    connectionSocket.send('{"message":"Type \'Help\' for a list of commands.\n"}'.encode())
    while True:
        connectionSocket.send('{"message":"What is your request?\n"}'.encode())
        req = json.loads(connectionSocket.recv(1024).decode())
        
        num1 = req["number1"]
        num2 = req["number2"]
        
        match req["command"]:
            case "random":
                randomService(connectionSocket, num1, num2)
            case "add":
                sumService(connectionSocket, num1, num2)
            case "subtract":
                dissumService(connectionSocket, num1, num2)
            case "exit":  
                connectionSocket.send('{"message":"Exiting program.\n"}'.encode())
                break
            case "help":
                helpService(connectionSocket)
            case _:
                connectionSocket.send('{"message":"Please input a proper command.\nType \'Help\' for a list of commands.\n"}'.encode())
    connectionSocket.close()
    
    

while True:
    connectionSocket, addr = serverSocket.accept()
    
    print(f'Connection established with {addr}')
    
    threading.Thread(target=contService, args=(connectionSocket,)).start()