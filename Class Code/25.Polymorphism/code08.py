

class Parent:

    def __init__(self):
        print("Parent Cons")

    def career(self,x):
        print("Doctor")

class Child(Parent):

    def __init__(self):
        super().__init__()
        print("Child Cons")

    def career(self,a,b):
        print("Youtuber")
        super().career(10)

obj = Child()
obj.career(20,30)

'''
print(Parent.__dict__)
print(Child.__dict__)
print(obj.__dir__())
'''
