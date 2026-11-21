
def decorFun(funRef):
    def innerFun(*args):
        print("Start Decor1")
        print(args)
        retVal = funRef(*args)
        print("End Decor2")
        return retVal
    return innerFun

@decorFun
def add(x,y):
    print("In add")
    return x+y

retVal = add(10,50)
print(add.__closure__[0].cell_contents)
