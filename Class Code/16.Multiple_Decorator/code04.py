

def decorFun(funRef):
    print("Start decoration")
    funRef()
    print("End decoration")
    '''
    def innerFun():
        print("Start Decoration")
        funRef()
        print("End Decoration")
    return innerFun
    '''
#@decorFun
def fun():
    print("In fun")

decorFun(fun)
