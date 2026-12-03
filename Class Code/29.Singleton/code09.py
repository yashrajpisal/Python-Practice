

from abc import ABCMeta, abstractmethod

class Demo(metaclass = ABCMeta):
    def __init__(self):
        print("Demo Const")
    def __new__(cls,*args,**kwargs):
        print("Memory allocation - Demo")
        return super().__new__(cls)

    @abstractmethod

    def fun(self):
        pass

class Demochild(Demo):
    def __init__(self):
        print("Demochild Const")
    def __new__(cls,*args,**kwargs):
        print("Memory allocation - Demochild")
        return super().__new__(cls)
    def fun(slef):
        print("In fun - Demochild")

print(type(Demo))
print(type(Demochild))

obj1 = Demochild()
print(obj1)
obj1.fun()
"""
obj2 = Demo()
print(obj2)
"""
