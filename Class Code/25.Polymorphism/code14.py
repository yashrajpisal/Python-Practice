
from abc import ABC

class Parent(ABC):

    def __init__(self):
        print("Parent Const")

class Parent2():

    def __init__(self):
        print("Parent2 Const")

Parent()
Parent2()
print(type(Parent))
print(type(Parent2))
#print(Parent.__mro__)
