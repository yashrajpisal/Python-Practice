

class SingletoneMeta(type):
    instance = None
    def __call__(cls,*args,**kwargs):
        if cls.instance is None:
            print("In call - metaclass")
            cls.instance = super().__call__(*args,**kwargs)
        return cls.instance

class Demo(metaclass = SingletoneMeta):

    def __init__(self):
        print("Demo constructor")

    def __new__(cls,*args,**kwargs):
        print("Memory allocation")
        return super().__new__(cls)

class Demochild(Demo):

    def __init__(self):
        print("Demochild constructor")

    def __new__(cls,*args,**kwargs):
        print("Memory allocation")
        return super().__new__(cls)
obj1 = Demo()
print(obj1)
obj2 = Demo()
print(obj2)
obj3 = Demochild()
print(obj3)
obj4 = Demochild()
print(obj4)

#print(type(Demo))
#print(type(Demochild))
