try:
    age= int(input("Enter your age:"))
    if age>=18:
        print("Your eligible for vote")
    else:
        raise ValueError("Your not eligible for vote")
except ValueError as e:
    print(e)
finally:
    print("voating is start")
