

print("Network connection open")
try:
    x = int(input("Enter num1 : "))
    y = int(input("Enter num2 : "))

    res = x/y
    
except ValueError:
    print("Wrong input format")
except ZeroDivisionError:
    print("Divied by zero")
except Exception:
    print("Handling code")
else:
    print("Result: ",res)
finally:
    print("Connection close")
print("End Code")
