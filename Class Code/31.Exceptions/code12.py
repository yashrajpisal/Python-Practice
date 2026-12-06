

print("Start code")

def voting(age):
    if age < 18:
        raise ValueError("Not eligible for voting")
    else:
        print("Eligible")

age = int(input("Enter your age : "))
try:
    voting(age)
except ValueError:
    print("Age Below 18")
print("End code")
