import socket
import json
import getpass

MAX = 10240

def printInstructions():
    print("Instructions: \n \
          1: Get the latest value of a stock.\n \
          2: Get the value of a stock at a specific date.\n \
          3: Get the top gainers and losers.\n \
          4: Get the simple moving average of a stock at specific date.\n \
          5: Get the current status of the market.\n \
          6: Get the ticker symbol of a company. \n \
          7: Add stock to favorites.\n \
          8: Get Favorites.\n \
          Press Q to quit.\n \
          Press H for help.")

def Login(s):
    print("LOGIN\n")
    username = input("Username: ")
    password = getpass.getpass("Password: ")
    request = "login|" + username + "|" + password
    s.send(request.encode())
    response = s.recv(MAX).decode()
    if response == "ERR":
        print("Invalid username or password.\n")
        Login(s)
    else:
        print("Successfully logged in.\n")
        global current_user
        current_user = username
        serveClient(s)

def Register(s):
    print("REGISTER\n")
    fname = input("First Name: ")
    lname = input("First Name: ")
    email = input("Email: ")
    username = input("Pick a username: ")
    password = input("Pick a password: ")
    request = "register|" + fname + "|" + lname + "|" + email + "|" + username + "|" + password
    s.sendall(request.encode())
    response = s.recv(MAX).decode()
    if response == "ERR":
        print("Username already in use.\n")
        Register(s)
    else:
        print("Successfully registered. You can now login.\n")
        Login(s)

def serveClient(s):
    printInstructions()
    while True:
        instruction = input("Instruction: ")
        if instruction == "q" or instruction == "Q":
            s.close()
            exit(1)
        elif instruction == "h" or instruction == "H":
            printInstructions()
            pass
        elif instruction == "1":
            stock = input("Stock: ")
            request = "currval|"+stock
        elif instruction == "2":
            stock = input("Stock: ")
            date = input("Date: ")
            request = "valdate|" + stock + "|" + date
        elif instruction == "3":
            request = "topgal"
        elif instruction == "4":
            stock = input("Stock: ")
            date = input("Date: ")
            request = "sma|" + stock + "|" + date
        elif instruction == "5":
            request = "status"
        elif instruction == "6":
            company = input("Company: ")
            request = "search|" + company
        elif instruction == "7":
            stock = input("Stock: ")
            request = "addfav|" + current_user + "|" + stock
        elif instruction == "8":
            request = "getfav|" + current_user
        else:
            request = "hello|world"
            
        s.sendall(request.encode())
        data = s.recv(MAX).decode().split("|")
        data_type = data[0]
        response = data[1]
        if data_type == "info":
            print(response)
        else:
            content = json.loads(response)
            [print(f"{key}: {value}") for key, value in content.items()]
        



def main():
    host = '127.0.0.1'
    port = 4000
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.connect((host, port))
    print("Connected to server\n")

    action = input("Press 1 to login. Press 2 to register: ")
    if action == "1":
        Login(s)
    elif action == "2":
        Register(s)
    else:
        print("error")
    # s.send("sma|IBM".encode())
    # response = s.recv(MAX).decode()
    # print(response)
    # s.close()

if __name__ == '__main__':
    main()
