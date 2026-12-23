from pathlib import Path

# Exercise: Read a File

# CREATE a text file with some content
base_dir = Path(__file__).resolve().parent
file_path = base_dir / "files/example.txt"

file_path.write_text(
    "Hello from Python file handling!\nLine 2: Tuples, sets, and dicts.\n",
    encoding="utf-8",
)

# OPEN the file in read mode
with open(file_path, "r", encoding="utf-8") as file:
    # READ its contents
    content = file.read()

# DISPLAY the contents
print(content)
# Exiting the `with` block closes the file automatically