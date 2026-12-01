


class Demo:
    def __init__(self):
        print("Demo Const")
        self.x  = 10
        self.y  = 20
       # print("Demo:",self)
       # print("Demo id:",id(self))


    def dispDemo(self):
        print(self.x)
        print(self.y)
        #print("Demo:",self)
        #print("Demo id:",id(self))

class DemoChild(Demo):
    def __init__(self):
        Demo.__init__(self)
        print("DemoChild Const")
       # print("DemoChild:",self)
       # print("DemoChild id:",id(self))
        

obj = DemoChild()
obj.dispDemo()
