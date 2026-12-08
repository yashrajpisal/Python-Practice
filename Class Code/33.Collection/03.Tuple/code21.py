


def fun(*args):
    print(args)
    print(id(args))
    
    args += (100,200)
    print(args)
    print(id(args))
fun(10,20,30)
