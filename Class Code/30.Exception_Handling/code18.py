
print("Start Code")

try:
    x = int(input("Enter num1 : "))
    y = int(input("Enter num2 : "))

    res = x/y

    print(res)
except ValueError:
    print("Wrong input format")
except ZeroDivisionError:
    print("Zero division not allowed")

print("End code")
