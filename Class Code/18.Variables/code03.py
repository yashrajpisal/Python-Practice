
class Demo:
    pass
    '''
    def __new__(cls):
        print("Memory allocation")
        return super().__new__(cls)
    def __init__(self):
        print("Constructor")
    '''

obj = Demo()
#obj = __new__(Demo)
#__init__(obj)
