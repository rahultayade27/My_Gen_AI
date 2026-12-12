
import os

# 1. Import OS module
import os

# 2. Get current working directory
print("Current Directory:", os.getcwd())

# 3. Get current directory in bytes
print("Current Directory in Bytes:", os.getcwdb())

# 4. List all files and folders
print("Files and Folders:", os.listdir())

# 5. Create a folder
if not os.path.exists("QA_Project"):
    os.mkdir("QA_Project")
    print("Folder created successfully")
else:
    print("Folder already exists")

# 6. Create nested folders
os.makedirs("QA_Project/Reports/Daily", exist_ok=True)
print("Nested folders created")

# 7. Check whether path exists
print("Path Exists:", os.path.exists("QA_Project"))

# 8. Check whether it is a file
print("Is File:", os.path.isfile("OS_Basics.py"))

# 9. Check whether it is a folder
print("Is Directory:", os.path.isdir("QA_Project"))

# 10. Join folder and file path
path = os.path.join("QA_Project", "report.txt")
print("Complete Path:", path)

# 11. Rename a file (example)
# os.rename("old.txt", "new.txt")

# 12. Delete a file (example)
# os.remove("report.txt")

# 13. Delete an empty folder (example)
# os.rmdir("EmptyFolder")
