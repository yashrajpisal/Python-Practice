

def fun(value):
    if value < 5:
        print("Value less than 5")
        exit()
    else:
        print("Value greater than 5")
data = int(input("Enter value : "))
try :
    fun(data)
except SystemExit:
    print("System exit")
print("End Code")
