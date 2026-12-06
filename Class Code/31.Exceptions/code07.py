

print("Start Code")
try:
    x = int(input("Enter num1 : "))
    y = int(input("Enter num2 : "))

    res = x/y
    
except ValueError:
    print("Wrong input format")
except ZeroDivisionError:
    print("Divide by Zero")
except Exception:
    print("Handling code")
else:
    print("result:",res)
print("End Code")
