try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    result = a / b
    print("Result:", result)

except ValueError:
    print("Invalid input")
except ZeroDivisionError: #eroor not handled 
    print("Cannot Divide by Zero")
