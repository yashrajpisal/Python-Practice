
#Deep Copy 

import copy

listObj1 = [[10,20,30],[40,50,60]]

print(listObj1)
listObj2 = copy.deepcopy(listObj1)
print(listObj2)
print(listObj1 is listObj2)

listObj1[0][2] = 35
print(listObj1)
print(listObj2)
