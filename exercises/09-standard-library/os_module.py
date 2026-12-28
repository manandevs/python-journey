# // Exercise: Operating System

# IMPORT the os module
import os

# DISPLAY the current working directory
print(f"The current working directory: {os.getcwd()}")

# DISPLAY all files and folders in the directory
print("Files and folders:")
for item in os.listdir():
    print(item)

# CREATE a new folder
folder_name = "new_folder"
os.makedirs(folder_name, exist_ok=True)

# CHECK if the folder exists
if os.path.isdir(folder_name):
    print(f"'{folder_name}' exists")
else:
    print(f"'{folder_name}' does not exist")