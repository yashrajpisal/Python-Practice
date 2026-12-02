


from abc import ABC, abstractmethod , ABCMeta

class Demo(metaclass = ABCMeta):
    
    def __init__(self):
        print("Constructor")

    #@abstractmethod
    def fun(self):
        pass

print(type(Demo))
print(Demo.__abstractmethods__)
Demo()
