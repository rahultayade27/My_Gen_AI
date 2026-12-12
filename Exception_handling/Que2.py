try:
    Number=int(input("enter your number: "))
    if Number>=25:
        print("Number is positive")
    else:
         print("Number is Negitive")
except ValueError:
        print("Getting error")
finally:
    print("the code is execute")
