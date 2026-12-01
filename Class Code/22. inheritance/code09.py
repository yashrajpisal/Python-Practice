


class Demo:
    def __init__(self):
        print("Demo Const")
        self.x  = 10
        self.y  = 20

    def dispDemo(self):
        print(self.x)
        print(self.y)

class DemoChild(Demo):
    def __init__(self):
        Demo.__init__(self)
        print("DemoChild Const")
        
        

obj = DemoChild()
obj.dispDemo()
print(obj.__dict__)
