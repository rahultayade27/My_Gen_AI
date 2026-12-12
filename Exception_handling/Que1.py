try:
    number=int(input("Enter your age: "))
except ValueError:
    print("enter proper data type value")
else:
    print("the value is right")
finally:
    print("this finally block always execute if try except else execute or not execute")