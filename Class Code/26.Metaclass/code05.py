



from abc import ABC, abstractmethod

class Parent():
    def __init__(self):
        print("Parent Const")

    @abstractmethod 
    def fun(self):
        pass

class Child:
    pass

Parent()
Child()

print(type(Parent))
print(type(Child))
