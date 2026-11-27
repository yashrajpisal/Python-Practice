

class Demo:
    #class variable
    x = 10
    def __new__(cls):
        print("In new method")
        print("Id demo:",id(cls))
        return super().__new__(cls)
    def __init__(self):
        print("In init: constructor")
        print("Id self:",id(self))

    def disp(s):
        print("In disp")


obj = Demo()
print(id(obj))
print(id(Demo))
print(obj.x)
obj.disp()
