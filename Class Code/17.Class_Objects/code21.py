import __main__

class Demo:
    x = 10
    def __new__(cls):
        print("In new ")
        return object.__new__(cls)
    def __init__(self):
        
        print("In init: constructor")

    def disp(self):
        print("In disp")
obj = Demo()
#1.__new__(Demo)
#2.__init__(loc)
print(obj.x)
obj.disp()
print(type(Demo))
print(__main__.__dict__)
