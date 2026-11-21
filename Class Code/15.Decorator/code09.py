

def outFunc(funRef):
    def innerFunc():
        print("Start inner function")
        funRef()
        print("End inner function")
    return innerFunc
def run():
    print("In run")

retRef = outFunc(run)
retRef()
