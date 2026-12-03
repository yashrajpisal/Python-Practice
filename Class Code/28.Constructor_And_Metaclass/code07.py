

class Demo:
    instance = None

    def __new__(cls,*args,**kwargs):
        if cls.instance is None:
            print("Memory allocation")
            cls.instance = super().__new__(cls)

        return cls.instance

obj1 = Demo()
obj2 = type.__call__(Demo)
print(obj1)
print(obj2)
