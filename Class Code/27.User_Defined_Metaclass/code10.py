

class Demo:
    demoInstance = 0

    def __new__(cls,*args,**kwargs):
        if cls.demoInstance < 2:
            cls.demoInstance +=1
            return super().__new__(cls)
        else:
            print("Object creation Restricted")

obj1 = Demo()
obj2 = Demo()
obj3 = Demo()
print(obj1)
print(obj2)
print(obj3)
print(obj1 is obj2)
print(obj2 is obj3)

