

class Parent:

    def __init__(self):
        print("Parent Cons")

    def career(self):
        print("Doctor")

class Child(Parent):

    def __init__(self):
        super().__init__()
        print("Child Cons")

obj = Child()
obj.career()
