

class DemoException(Exception):
    
    def __init__(self,msg):
        print("DemoException Constructor")

class Normal:
    counter = 1
    def __init__(self):
        print("Constructor")

    def fun(self):
        if self.counter < 5:
            raise DemoException("Value less than 1")
        else:
            print("Counter...")
            self.counter -= 1


obj = Normal()
obj.fun()
obj.fun()
print("End Code")
