


class Demo:
    x = 10
    y = 20
    @classmethod
    def fun(cls):
        print("In class method")
        print(cls)
        print(cls.x)                     #clas.x
        print(Demo.y)
Demo.fun()
print(Demo)
