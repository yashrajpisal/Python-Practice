

class Demo:
    def __init__(self):
        self.x = 10
        self._y = 20
        self.__z = 30

obj = Demo()
print(obj.__dict__)
