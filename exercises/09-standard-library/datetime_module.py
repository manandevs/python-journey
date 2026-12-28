# // Exercise: Date and Time

# IMPORT datetime
from datetime import datetime

# DISPLAY the current date
now = datetime.now()
print(f"Current date and time: {now.strftime('%d-%m-%Y')}")

# DISPLAY the current time
now = datetime.now()
print(f"Current date and time: {now.strftime('%H:%M:%S')}")

# CREATE a specific date
user_input = input("Enter your birth date (DD-MM-YYYY): ")
birth_date = datetime.strptime(user_input, "%d-%m-%Y")

age = now.year - birth_date.year
if (now.month, now.day) < (birth_date.month, birth_date.day):
    age -= 1

print(f"You are {age} years old")

# CALCULATE the difference between two dates
start_date = datetime(2026, 1, 1)
end_date = datetime(2026, 12, 28)

difference = end_date - start_date

print(f"Difference: {difference.days} days")