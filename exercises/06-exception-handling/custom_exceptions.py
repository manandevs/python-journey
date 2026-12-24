# Exercise: Custom Exception


# CREATE a custom exception named 'AgeError'
class AgeError(Exception):
    """Raised when the provided age is below the minimum allowed value."""


def check_age(age: int) -> None:
    # IF the age is less than 18, RAISE AgeError
    if age < 18:
        raise AgeError("Age must be 18 or older.")


# ASK the user to enter their age, validate it, and HANDLE exceptions
try:
    age = int(input("Enter your age: "))
    check_age(age)
except ValueError:
    print("Invalid input: please enter a whole number.")
except AgeError as exc:
    print(f"Error: {exc}")
else:
    print(f"Valid age ({age}).")