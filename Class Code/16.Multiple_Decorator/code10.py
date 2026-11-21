

def decorFun(funRef):
    def innerFun():
        print("Start decoration")
        #funRef()
        print("End decoration")
    return innerFun

#@decorFun
def fun():
    print("In fun")
fun = decorFun(fun)
print(fun.__closure__)
fun()

