from pathlib import Path

# Exercise: Append Content
base_dir = Path(__file__).resolve().parent
file_path = base_dir / "files/journal.txt"

# CREATE a text file
file_path.write_text("Entry 1: Started learning Python.\n", encoding="utf-8")

# OPEN the file in append mode
with open(file_path, "a", encoding="utf-8") as file:
# ADD a new line without removing existing content
    file.write("Entry 2: Practiced append mode.\n")

# CLOSE the file

# READ and DISPLAY all contents
with open(file_path, "r", encoding="utf-8") as file:
    content = file.read()
    print(content)