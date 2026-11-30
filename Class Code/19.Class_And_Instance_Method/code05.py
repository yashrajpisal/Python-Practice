

class Player:
    #class variable
    team = "India"

    def __init__(self,playerName,jerNo):
        print("In constructor")
        print(self)
        self.playerName = playerName
        self.jerNo = jerNo

obj1 = Player("Virat",18)
print(obj1)
obj2 = Player("MSD",7)
print(obj2)
obj3 = Player("Rohit",45)
print(obj3)
