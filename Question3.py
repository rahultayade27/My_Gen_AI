class Employee:
    def __init__(self,EmpName:str,EmpId:int,Desigantion:str,salary:float):
        self.EmpName=EmpName
        self.EmpID=EmpId
        self.Desigantion=Desigantion
        self.salary=salary

    def EmployeeDetails(self):
        return(f"EmployeeName is {self.EmpName}, EmpId is {self.EmpID}, Desigantion is{self.Desigantion}, employee salary is {self.salary}")


employees1= Employee("Rahul",1,"QA",6.25)
employees2= Employee("Pooja",2,"TA",3.25)
employees3= Employee("Priya",3,"BA",10.25)

print(employees1.EmployeeDetails())
print(employees2.EmployeeDetails())
print(employees3.EmployeeDetails())