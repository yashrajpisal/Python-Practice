


class Demo:
    def __init__(self):
        print("Demo Const")

    def dispDemo(self):
        print("Instance method")

class DemoChild(Demo):
    def __init__(self):
        print("DemoChild Const")
        #pass

obj = DemoChild()
obj.dispDemo()
