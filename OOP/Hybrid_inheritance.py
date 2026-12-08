class Employee:
    def EmployeeName(self):
        print("Employee Name: Rahul")

class ManualTesting(Employee):
    def Manual(self):
        print("Performing Manual Testing")

class AutomationTesting(Employee):
    def Automation(self):
        print("Performing Automation Testing")

class QAEngineer(ManualTesting,AutomationTesting):
    def QA(self):
        print("QA can perfrom both testing")    

Skill= QAEngineer()


Skill.EmployeeName()
Skill.Manual()
Skill.Automation()
Skill.QA()