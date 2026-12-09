import csv


#A. Reading a CSV file

#with open("FileHandling/Employee.csv", "r") as file:
  #  reader = csv.reader(file)

    #for row in reader:
    #    print(row)


#B. Writing a CSV file

with open("FileHandling/Employee.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Department", "Salary"])
    writer.writerow(["Rahul", "QA", 30000])
    writer.writerow(["Pooja", "Development", 40000])