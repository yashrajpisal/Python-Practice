

def outerFunc(funcRef):
    def innerFunc():
        print("Start inner function")
        funcRef()
        print("End inner function")
    return innerFunc

@outerFunc
def run():
    print("In run")

run()
#run = outerFunc(run)
#run()
