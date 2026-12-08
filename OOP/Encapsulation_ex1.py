class Employee:

    def __init__(self):
        self.EMPName="Rahul"
        self._Dept="QA Testing"
        self.__Salary="5000"

    def DisplaySalary(self):
        print("the salary is ", self.__Salary)

ShowData = Employee()

print(ShowData.EMPName);
print(ShowData._Dept);
ShowData.DisplaySalary();