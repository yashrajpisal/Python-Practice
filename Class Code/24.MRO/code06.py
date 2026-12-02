
class Demo(object):

    def __init__(self):
      
        print("Demo constructor")
        super().__init__()
    
class A(Demo):

    def __init__(self):
        print("A constructor")
        super().__init__()

class B(Demo):
    
    def __init__(self):
        print("B constructor")
        super().__init__()

class C(Demo):

    def __init__(self):
        print("C constructor")
        super().__init__()


class X(A,B):

    def __init__(self):
        print("X constructor")
        super().__init__()

class Y(B,C):

    def __init__(self):
        print("Y constructor")
        super().__init__()

class Z(X,Y):

    def __init__(self):
        print("Z constructor")
        super().__init__()

#Z()
print(Z.__mro__)
