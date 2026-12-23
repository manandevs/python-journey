from pathlib import Path

# Exercise: File Paths
base_dir = Path(__file__).resolve().parent

# CREATE a Path object for a file
file_path = base_dir / "files" / "example.txt"

# CHECK if the file exists
exists = file_path.exists()

# DISPLAY the result, file name, and file extension
print(f"Exists: {exists}")
print(f"File name: {file_path.name}")
print(f"File extension: {file_path.suffix}")