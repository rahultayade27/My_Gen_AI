class Student:
    def __init__(self,Name,grade):
        self.Name=Name
        self.grade=grade

StudName=Student("Rahul","A") 
StudName1=Student("Pooja","B") 

print(StudName.Name,StudName.grade)
print(StudName1.Name,StudName.grade)