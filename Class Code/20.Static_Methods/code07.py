


class Demo:
    x = 10
    y = 20
    def __init__(self,a,b):
        print("Constructor")
        self.a = a
        self.b = b
    @classmethod
    def clsFun(cls):
        print("In Class method")
        print(cls.x)
        print(cls.y)
 
    def instaFun(self):
        print("In instance method")
        print(self.a)
        print(self.b)
    
obj1 = Demo(50,60)
print(obj1.a)
print(obj1.b)
print(obj1.x)
print(obj1.y)

