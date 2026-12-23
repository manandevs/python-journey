from pathlib import Path

# Exercise: Write to a File
base_dir = Path(__file__).resolve().parent
file_path = base_dir / "files/example.txt"

# CREATE or open a text file in write mode
with open(file_path, "w", encoding="utf-8") as file:
    
# WRITE your name
    file.write("Manan\n")

# WRITE a second line

    file.write("Learning Python file handling.\n")

# CLOSE the file

# OPEN the file again
with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()

# DISPLAY its contents
    print(content)