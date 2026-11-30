

class Player:
    #class variable
    team = "India"

    def __init__(self,playerName,jerNo):
        print("In constructor")
        
        self.playerName = playerName
        self.jerNo = jerNo

print(Player.team)
Player.team = "Bharat"
obj1 = Player("Virat",18)
print(obj1.team)
obj2 = Player("MSD",7)
print(obj2.team)
obj3 = Player("Rohit",45)
print(obj3.team)
