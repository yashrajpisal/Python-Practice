


class Demo:
    x = 10
    y = 20
    @classmethod
    def fun(cls):
        print("In class method")
        print(Demo.x)                     #clas.x
        print(Demo.y)
        print(x)
Demo.fun()
