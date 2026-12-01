# Q4. Demonstrate the use of assert statement

try:
    marks = int(input("Enter marks (0 to 100): "))

    assert 0 <= marks <= 100, "Marks must be between 0 and 100."

    print("Valid marks:", marks)

except ValueError:
    print("Please enter an integer.")
except AssertionError as error:
    print("AssertionError:", error)
