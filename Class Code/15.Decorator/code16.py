

def outerFunc(funcRef):
    def innerFunc():
        print("Start inner function")
        funcRef()
        print("End inner function")
    return innerFunc
def run():
    print("In run")
run()
#retRef = outerFunc(run)
#retRef()
