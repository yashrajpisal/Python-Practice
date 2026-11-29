

class Demo:
    x = 10
    def __init__(self):
        print("In constructor")
obj = Demo()
print(Demo.x)
print(Demo.x)
print(obj.__dict__)
