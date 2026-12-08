class ManualTesting:
    def Manual(self):
        print("Performing Manual Testing")

class AutomationTesting():
    def Automation(self):
        print("Performing Automation Testing")

class QAEngineer(ManualTesting,AutomationTesting):
    def QA(self):
        print("QA can perfrom both testing")

Skill=QAEngineer()

Skill.Manual()
Skill.Automation()
Skill.QA()