


class Demo:

    def __init__(self):
        print("Demo constructor")

    def disp(self,*args):
        print("Second Disp")


obj = Demo()
obj.disp(10)
obj.disp(20,30)
