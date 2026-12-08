

from collections import namedtuple

emp = namedtuple("Employee",["empid","empSal"])
obj = emp(10,20.5)
print(obj.empid)
print(obj.empSal)
