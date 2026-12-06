
print("Start Code")

try:
    x = int(input("Enter num1 : "))
    y = int(input("Enter num2 : "))

    res = x/y

    print(res)
except TypeError:
    print("Wrong input format")
except ZeroDivisionError:
    print("Zero division not allowed")
except Exception:
    print("Konipan Yeude")
print("End code")
