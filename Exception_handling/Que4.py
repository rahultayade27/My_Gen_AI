try:
    EmpName=str(input("Enter your name:"))
    age=int(input("enter your age:"))
    salary=int(input("enter your salary:"))
    if age<=18 or salary>=0:
        print("Registranino is succesfully")
    raise ValueError("Registranino is unsuccesfull")
except ValueError as e:
    print(e)
finally:
    print("registration is completed")

