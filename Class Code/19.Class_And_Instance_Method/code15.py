


class Demo:
    x = 10
    @classmethod
    def fun(cls):
        print("In class method")
        print(Demo.x)                     #clas.x
        print(x)
Demo.fun()
