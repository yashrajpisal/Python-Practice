

class Demo:

    def __demo__(self):
        print("Constructor")

    def __new__(cls,*args,**kwargs):
        print("Memory Allocation")
        return super().__new__(cls)

    def __call__(self):
        print("call Method")


obj1 = Demo()
print(obj1)
obj1()
