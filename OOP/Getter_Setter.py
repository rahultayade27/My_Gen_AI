class Employee:

    def __init__(self):
        self.__salary = 30000

    # Getter method
    def GetSalary(self):
        return self.__salary

    # Setter method
    def SetSalary(self, amount):

        if amount >= 10000:
            self.__salary = amount
            print("Salary updated successfully")
        else:
            print("Salary cannot be less than 10000")


Revised_salary = Employee()

# Get original salary
print("Original Salary:", Revised_salary.GetSalary())

# Update salary
Revised_salary.SetSalary(45000)

# Get updated salary
print("Revised Salary:", Revised_salary.GetSalary())