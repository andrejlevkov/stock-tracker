class User:
    def __init__(self, fname, lname, email, username, password):
        self.fname, self.lname, self.email, self.username, self.password = fname, lname, email, username, password
        self.favorites = list()
    
    def AddToFavorites(self, stock):
        self.favorites.append(stock)

    def GetFavorites(self):
        return self.favorites
    
    def getUsername(self):
        return self.username
    
    def getPassword(self):
        return self.password