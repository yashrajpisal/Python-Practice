

class Demo:
    x = 10
    y = 50
    def __init__(self):
        print("In constructor")
        self.x = 20
        y = 30

obj = Demo()

print(obj.x)
print(Demo.x)
print(obj.y)

