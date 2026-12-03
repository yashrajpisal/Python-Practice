


class Demo(type):

    def __call__(cls,*args,**kwargs):
        print("In demo call")
        return super().__call__(*args,**kwargs)
class Demo1(metaclass = Demo):
    pass
obj = Demo1()
