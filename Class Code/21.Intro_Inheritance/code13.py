


class Demo:
    z = 30
    def __init__(self):
        self.x = 10
        self.y = 20

    def instFun(self):
        print("Instance method")
    
    @classmethod
    def clsFun(cls):
        print("Class Method")

    @staticmethod
    def staticFun():
        print("Static Method")
        print(x)
        print(y)
        print(z)
obj = Demo()
#obj.instFun()
obj.staticFun()
