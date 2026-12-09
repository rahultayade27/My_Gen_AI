import json

#A. Reading a JSON file
#with open("FileHandling/Student.json", "r") as file:
   # data = json.load(file)

#print(data)
#print(data["Name"])
#print(data["Department"])



#B. Writing a JSON file

Student = {
    "Name": "Rahul",
    "Department": "QA",
    "Salary": 30000
}

with open("FileHandling/employee.json", "w") as file:
    json.dump(Student, file, indent=4)