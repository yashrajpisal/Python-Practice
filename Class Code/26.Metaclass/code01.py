



from abc import ABC, abstractmethod

class Parent(ABC):
    def __iniyt__(self):
        print("Parent Const")

    @abstractmethod 
    def fun(self):
        pass

obj = Parent()
