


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
        print(self.a)
    def instaFun(self):
        print("In instance method")
        print(self.a)
        print(self.b)
        
Demo.clsFun()        
obj = Demo(50,60)
obj.instaFun()

