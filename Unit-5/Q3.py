# Q3. Define and raise a user-defined exception

class InvalidAgeError(Exception):
    """Raised when the entered age is below 18."""
    pass

try:
    age = int(input("Enter your age: "))

    if age < 18:
        raise InvalidAgeError("Age must be 18 or above.")

    print("You are eligible.")

except ValueError:
    print("Please enter a valid number.")
except InvalidAgeError as error:
    print("Custom exception:", error)
