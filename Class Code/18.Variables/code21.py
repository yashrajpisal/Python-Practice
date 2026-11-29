


class Demo:
    x = 10
    def __init__(self):
        print("Constructor")

obj1 = Demo()
obj2 = Demo()
print(obj1.x)
print(obj2.x)
print("obj1.x id:",id(obj1.x),"obj2.x id:",id(obj2.x))
obj1.x = 50
print(obj1.x)
print(obj2.x)
print("obj1.x id:",id(obj1.x),"obj2.x id:",id(obj2.x))

