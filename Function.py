def greet():
    print("hello Rahul");

greet()


#Function with Parameters
#Parameters allow us to pass values to a function.

def greet(Name):
    print("Hello",Name);

greet("Rahul")
greet("Pooja")


#Function with Return Value

#return sends a value back from the function.

def add(a, b):# intendetion
    return a + b

result = add(10, 20)
print(result)


def add(a,b):
    output= a+b
    return output;

Y= add(4,5)
 
print(Y);