

class DemoException(Exception):
    pass

class Normal:
    counter = 1
    def __init__(self):
        print("Constructor")

    def fun(self):
        if counter < 1:
            raise DemoException("Value less than 1")

obj = Normal()
