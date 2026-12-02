



from abc import ABC, abstractmethod

class Parent(ABC):
    def __init__(self):
        print("Parent Const")

    #@abstractmethod 
    def fun(self):
        pass

class Child:
    pass

obj = Parent()
