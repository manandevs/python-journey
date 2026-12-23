import csv
from pathlib import Path

# Exercise: Student CSV
base_dir = Path(__file__).resolve().parent
csv_path = base_dir / "files/students.csv"

students = [
    {"name": "Ali", "age": 24, "course": "Python Programming"},
    {"name": "Sara", "age": 22, "course": "Web Development"},
    {"name": "Bilal", "age": 25, "course": "Data Structures"},
]

# CREATE a CSV file
with open(csv_path, "w", newline="", encoding="utf-8") as file:
# ADD column headers for name, age, and course
    writer = csv.DictWriter(file, fieldnames=["name", "age", "course"])
    writer.writeheader()
    writer.writerows(students)

# ADD at least three students


# READ the CSV file
with open(csv_path, "r", newline="", encoding="utf-8") as file:

# DISPLAY each student's information
    reader = csv.DictReader(file)
    for row in reader:
        print(f"Name: {row['name']} | Age: {row['age']} | Course: {row['course']}")
