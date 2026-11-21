

def decorFun(ref):
    print("Start Code")
    ref()
    print("End Code")
   
def fun():
    x = 10
    print("In fun x: ",x)

retVal = decorFun(fun)
print(decorFun.__closure__)
