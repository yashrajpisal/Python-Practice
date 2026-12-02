

class Parent:

    def __init__(self):
        print("Parent Cons")

    def career(self):
        print("Doctor")

class Child(Parent):

    def __init__(self):
        super().__init__()
        print("Child Cons")

    def career(self):
        print("Youtuber")
obj = Child()
obj.__class__.career()

'''
print(Parent.__dict__)
print(Child.__dict__)
print(obj.__dir__())
'''
