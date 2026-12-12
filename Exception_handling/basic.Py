
# ==========================================
# PYTHON ERROR HANDLING - COMPLETE NOTES
# ==========================================

# 1. Import required modules
import os
import json


# ==========================================
# 2. BASIC TRY AND EXCEPT
# ==========================================
# try: Contains code that may generate an error.
# except: Handles the error.

try:
    a = 10
    b = 0

    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")


# ==========================================
# 3. VALUE ERROR
# ==========================================
# ValueError occurs when the input value is invalid.

try:
    number = int("abc")
    print(number)

except ValueError:
    print("Error: Please enter a valid number!")


# ==========================================
# 4. TYPE ERROR
# ==========================================
# TypeError occurs when incompatible data types
# are used together.

try:
    result = 10 + "Python"
    print(result)

except TypeError:
    print("Error: Cannot add integer and string!")


# ==========================================
# 5. ZERO DIVISION ERROR
# ==========================================
# ZeroDivisionError occurs when dividing by zero.

try:
    result = 100 / 0

except ZeroDivisionError:
    print("Error: Division by zero is not allowed!")


# ==========================================
# 6. FILE NOT FOUND ERROR
# ==========================================
# FileNotFoundError occurs when a file does not exist.

try:
    with open("unknown.txt", "r") as file:
        print(file.read())

except FileNotFoundError:
    print("Error: File does not exist!")


# ==========================================
# 7. INDEX ERROR
# ==========================================
# IndexError occurs when accessing an invalid list index.

try:
    numbers = [10, 20, 30]

    print(numbers[5])

except IndexError:
    print("Error: List index does not exist!")


# ==========================================
# 8. KEY ERROR
# ==========================================
# KeyError occurs when a dictionary key is missing.

try:
    employee = {
        "Name": "Rahul",
        "Department": "QA"
    }

    print(employee["Salary"])

except KeyError:
    print("Error: Dictionary key not found!")


# ==========================================
# 9. NAME ERROR
# ==========================================
# NameError occurs when a variable is not defined.

try:
    print(employee_name)

except NameError:
    print("Error: Variable is not defined!")


# ==========================================
# 10. ATTRIBUTE ERROR
# ==========================================
# AttributeError occurs when an object does not
# have the requested attribute or method.

try:
    number = 100
    number.append(200)

except AttributeError:
    print("Error: Attribute or method does not exist!")


# ==========================================
# 11. PERMISSION ERROR
# ==========================================
# PermissionError occurs when access is denied.
# This example attempts to open a restricted file.

try:
    with open("restricted.txt", "w") as file:
        file.write("Testing")

except PermissionError:
    print("Error: Permission denied!")


# ==========================================
# 12. MULTIPLE EXCEPTIONS
# ==========================================
# We can handle different exceptions separately.

try:
    number = int(input("Enter a number: "))
    result = 100 / number

    print("Result:", result)

except ValueError:
    print("Error: Enter numbers only!")

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")


# ==========================================
# 13. ELSE BLOCK
# ==========================================
# else executes only when no error occurs in try.

try:
    number = int(input("Enter your age: "))

except ValueError:
    print("Invalid age!")

else:
    print("Your age is:", number)


# ==========================================
# 14. FINALLY BLOCK
# ==========================================
# finally always executes, whether error occurs or not.

try:
    print("Program started")

    result = 10 / 2
    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero!")

finally:
    print("Program completed")


# ==========================================
# 15. RAISE KEYWORD
# ==========================================
# raise is used to generate an exception manually.

try:
    age = 15

    if age < 18:
        raise ValueError("Age must be 18 or above")

    print("Eligible")

except ValueError as e:
    print("Error:", e)


# ==========================================
# 16. EXCEPTION AS E
# ==========================================
# 'as e' stores the error message in variable e.
# Exception catches unexpected errors.

try:
    result = 10 / 0

except Exception as e:
    print("Unexpected error:", e)


# ==========================================
# 17. JSON DECODE ERROR
# ==========================================
# JSONDecodeError occurs when JSON data is invalid.

try:
    data = json.loads('{"Name": "Rahul",}')

    print(data)

except json.JSONDecodeError:
    print("Error: Invalid JSON format!")


# ==========================================
# 18. ROBUST SCRIPT - QA EXAMPLE
# ==========================================
# Read employee details from a JSON file.
# Handle missing file, invalid JSON and missing keys.

try:
    with open("employee.json", "r") as file:

        employee = json.load(file)

        name = employee["Name"]
        department = employee["Department"]

        print("Employee Name:", name)
        print("Department:", department)

except FileNotFoundError:
    print("Error: Employee file not found!")

except json.JSONDecodeError:
    print("Error: Invalid JSON data!")

except KeyError as e:
    print("Error: Missing employee detail:", e)

except PermissionError:
    print("Error: Permission denied!")

except Exception as e:
    print("Unexpected error:", e)

finally:
    print("QA script execution completed!")


# ==========================================
# END OF PYTHON ERROR HANDLING
# ==========================================
