
# Q2. Exception Handling using try, except, else and finally

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b

except:
    print("An error occurred!")

else:
    print("Division =", result)

finally:
    print("Program completed!")
