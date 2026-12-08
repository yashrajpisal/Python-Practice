

tplObj = (10,"Kanha",20.5,True,10)
print(tplObj)

try:
    tplObj[1] = "Badhe"
except TypeError as e:
    print(type(e))
print(tplObj)

