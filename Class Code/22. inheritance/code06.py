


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
        print("DemoChild Const")
        #pass

obj = DemoChild()
obj.dispDemo()
