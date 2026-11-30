

class Player:
    #class variable
    team = "India"

    def __new__(cls,*args,**kwargs):
        print("Memory allocation")
        return super().__new__(cls)
    def __init__(self,playerName,jerNo):
        print("In constructor")
        self.playerName = playerName
        self.jerNo = jerNo

obj1 = Player("Virat",18)
obj2 = Player("MSD",7)
obj3 = Player("Rohit",45)
