

class Demo:
    x = 10
    def __new__(cls):
        print("In new Methon")
        return super().__new__(cls)
    def __init__(self):
        print("In init: constructor")

Demo()                 # __new__()__init__()
