


from abc import abstractmethod , ABC

class Parent(ABC):
    def __init__(self):
        print("Parent Const")

    def career(self):
        print("Doctor")
    @abstractmethod
    def marry(self):
        pass

obj = Parent()
