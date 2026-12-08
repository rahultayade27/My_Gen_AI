
from abc import ABC, abstractmethod

class Salary(ABC):

    @abstractmethod
    def SalaryDetails(self):
        pass


class Developer(Salary):

    def __init__(self, salary):
        self.salary = salary

    def SalaryDetails(self):
        print("The Developer salary is:", self.salary)


class Tester(Salary):

    def __init__(self, salary):
        self.salary = salary

    def SalaryDetails(self):
        print("The Tester salary is:", self.salary)


D_salary = Developer(100000)
D_salary.SalaryDetails()

T_salary = Tester(50000)
T_salary.SalaryDetails()
