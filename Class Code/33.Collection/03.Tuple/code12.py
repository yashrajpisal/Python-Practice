

tplObj = 10,20,30,40
print(tplObj)
print(type(tplObj))
a,b,c,d = tplObj
print("Original values of a:",a)
print("Original values of b:",b)
print(c)
print(d)
print("*****Post Swapping*****")
a,b = c,d
print("swapped values of a:",a)
print("swapped values of b:",b)
print(c)
print(d)

print("*****Extended Unpaking****")
x,*y = tplObj
print(x)
print(y)
print(type(x))
print(type(y))
