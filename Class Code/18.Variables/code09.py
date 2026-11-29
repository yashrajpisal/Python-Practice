class Player:
    team = "India"
    def __new__(cls):
        print("Memoery allocation")
        return super().__new__(cls)
    def __init__(self):
        self.playerName = "Virat"
        self.jerNo = 18
        print("Constructor")

obj = Player()

print(globals())                    # __main__.dict
print("**********************************************")
print(Player.__dict__)
print("**********************************************")
print(obj.__dict__)
