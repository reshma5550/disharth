def add(a, b):
    return a + b
    
def subtract(a, b):
    return a - b
    
def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

try:
    operation = input("operation (+, -, *, /): ")
    a = float(input("First number: "))
    b = float(input("Second number: "))

    if operation == "+":
       print(add(a, b))
    elif operation == "-":
       print(subtract(a, b))
    elif operation == "*":
       print(multiply(a, b))
    elif operation == "/":
       print(divide(a, b))
    else:
       print("Invalid operation")
except ValueError:
    print("Invalid input!")
except ZeroDivisionError:
    print("Can't divide by zero")

