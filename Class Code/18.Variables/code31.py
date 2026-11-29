

class Employee:
    '''
    def __new__(cls,*args,**kwargs):
        print("Memory allocation")
        return super().__new__(cls)
    '''
    def __init__(self,empId,empName):
        print("Constructor")
        self.empId = empId
        self.empName = empName

obj1 = Employee(10,"Kanha")             # __init__(obj1,10,"Kanha")
    #__new__(Employee , 10 , "Kanha")
    #__init__(obj1,10,"kanha")

obj2 = Employee(15,"Ashish")             # __init__(obj2,15,"Ashish")
    #__new__(Employee , 15 , "Ashish")
    #__init__(obj2,15,"Ashish")

print(obj1.empId)
print(obj1.empName)
print(obj2.empId)
print(obj2.empName)


