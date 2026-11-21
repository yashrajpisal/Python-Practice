

def decorFun(funRef):
    def innerFun( **kwargs):
        print("Start decoration")
        funRef(**kwargs)
        print("End decoration")
    return innerFun
@decorFun
def add(x,y):
    print("x : ",x)
    print("y : ",y)
    print("add : ",x+y)
#add = decorFun(add)
add(5,7,y = 50,x = 20)
