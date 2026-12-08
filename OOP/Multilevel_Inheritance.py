class Company:
    def CompanyName(self):
        print("Infosys")

class Employee(Company):
    def EmployeeName(self):
        print("Rahul")

class Tester(Employee):
    def Testing(self):
        print("Performing Software Testing")


Test= Tester()

Test.CompanyName()
Test.EmployeeName()
Test.Testing()