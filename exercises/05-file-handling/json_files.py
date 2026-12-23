import json
from pathlib import Path

# Exercise: JSON Data
base_dir = Path(__file__).resolve().parent
json_path = base_dir / "files/user.json"

# CREATE a dictionary containing user information
user_data = {
    "name": "Manan",
    "role": "Full-Stack Developer",
    "active": True,
    "skills": ["Python", "TypeScript", "Next.js"],
    "contact": {
        "location": "Islamabad",
    },
}

# SAVE the dictionary into a JSON file
with open(json_path, "w", encoding="utf-8") as file:
    json.dump(user_data, file, indent=4)

# READ the JSON file
with open(json_path, "r", encoding="utf-8") as file:
# CONVERT the JSON data back into Python data
    loaded_data = json.load(file)

# DISPLAY the result
print(loaded_data)
print(f"Type: {type(loaded_data).__name__}")
print(f"Name: {loaded_data['name']} | City: {loaded_data['contact']['location']}")