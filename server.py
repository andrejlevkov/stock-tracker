import socket, threading, os
import User
from util import *

MAX = 10240
users = {"andrej": User.User("Andrej", "Levkov", "andrejlevkov@gmail.com", "andrej", "andrej123")}

def serveClient(sc):
    while True:
        data = sc.recv(MAX).decode().split("|")
        print(data)
        instruction = data[0]
        if instruction == "register":
            fname = data[1]
            lname = data[2]
            email = data[3]
            username = data[4]
            password = data[5]
            if username in users:
                sc.sendall("ERR".encode())
            else:
                users[username] = User.User(fname, lname, email, username, password)
                sc.sendall("OK".encode())
        elif instruction == "login":
            username = data[1]
            password = data[2]
            validUser = authenticateUser(username, password)
            if not validUser:
                sc.sendall("ERR".encode())
            else:
                sc.sendall("OK".encode())
        #value by date, current value, top gainers and losers, sma, market satus
        elif instruction == "currval":
            stock = data[1]
            response = "data|" + getStockLatestValue(stock)
            sc.sendall(response.encode())
        elif instruction == "valdate":
            stock = data[1]
            date = data[2]
            response = "data|" + getStockValueByDate(stock, date)
            sc.sendall(response.encode())
        elif instruction == "topgal":
            response = "data|" + getTopGainersAndLosers()
            sc.sendall(response.encode())
        elif instruction == "sma":
            stock = data[1]
            date = data[2]
            response = "data|" + getSMA(stock, date)
            sc.sendall(response.encode())
        elif instruction == "status":
            response = "data|" + getMarketStatus()
            sc.sendall(response.encode())
        elif instruction == "search":
            company = data[1]
            response = "info|" + searchTicker(company)
            sc.sendall(response.encode())
        elif instruction == "addfav":
            username = data[1]
            stock = data[2]
            users[username].AddToFavorites(stock)
            response = "info|Stock added to favorites successfully."
            sc.sendall(response.encode())
        elif instruction == "getfav":
            username = data[1]
            favorites = users[username].GetFavorites()
            response = "info|" + json.dumps(favorites)
            sc.sendall(response.encode())
        else:
            response = "info|Invalid instruction"
            sc.send(response.encode())
            

def authenticateUser(username, password):
    if username not in users:
        return False
    user = users[username]
    if user.getPassword() == password:
        return True
    else:
        return False

def main():
    host = '127.0.0.1'
    port = 4000
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    s.bind((host, port))
    s.listen(5)
    print("Server listening on port 4000...")
    while True:
        sc, addr = s.accept()
        print("Client connected")
        t = threading.Thread(target=serveClient, args=(sc,))
        t.start()

    s.close()

if __name__ == '__main__':
    main()