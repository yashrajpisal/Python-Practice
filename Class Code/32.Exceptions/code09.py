

def fun():
    while True:
        print("In fun")

try :
    fun()
except BaseException:
    print("Exception Catch")

print("End Code")
