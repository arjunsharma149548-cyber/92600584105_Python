
# Q1. Demonstrate different types of errors and exceptions in Python

print("Different Types of Errors and Exceptions\n")

# 1. NameError
try:
    print(unknown_variable)
except NameError:
    print("1. NameError: Variable is not defined")

# 2. TypeError
try:
    result = 10 + "5"
except TypeError:
    print("2. TypeError: Cannot add integer and string")

# 3. ValueError
try:
    number = int("hello")
except ValueError:
    print("3. ValueError: Invalid value for integer conversion")

# 4. ZeroDivisionError
try:
    result = 10 / 0
except ZeroDivisionError:
    print("4. ZeroDivisionError: Cannot divide by zero")

# 5. IndexError
try:
    numbers = [1, 2, 3]
    print(numbers[5])
except IndexError:
    print("5. IndexError: List index out of range")

# 6. KeyError
try:
    student = {"name": "Aman"}
    print(student["age"])
except KeyError:
    print("6. KeyError: Dictionary key not found")

# 7. SyntaxError (Example)
# SyntaxError occurs when Python syntax is incorrect.
# Example: print("Hello"

print("\nProgram completed successfully.")
