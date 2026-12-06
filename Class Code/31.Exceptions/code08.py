

print("Start Code")
try:
    x = int(input("Enter num1 : "))
    y = int(input("Enter num2 : "))

    res = x/y
    print("result:",res)

    
except ValueError:
    print("Wrong input format")
except ZeroDivisionError:
    print("Divied by zero")
except Exception:
    print("Handling code")
finally:
    print("Connection close")
print("End Code")
