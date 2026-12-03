


class Parent:

    def __init__(self):
        print("constructor")

    def __new__(cls,*args,**kwargs):
        print("Memory Allocation")
        return super().__new__(cls)

    def __call__(cls,*args,**kwargs):
        print("Parent call method")

obj = Parent()
obj = type(Parent).__call__(Parent)
'''

Parent() => 
1) type(Parent).__call__(Parent) or type().__call__(Parent)
2) Parent.__new__(Parent)
3) Parent.__init__(obj)
'''
