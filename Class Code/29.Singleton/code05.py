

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
        print("Demo Memory allocation")
        return super().__new__(cls)

class Demochild(Demo):

    def __init__(self):
        print("Demochild constructor")

    def __new__(cls,*args,**kwargs):
        print("Demochild Memory allocation")
        return super().__new__(cls)
obj1 = type(Demochild).__call__(Demochild)
print(obj1)
obj2 = Demochild()
print(obj2)
#print(type(Demo))
#print(type(Demochild))
