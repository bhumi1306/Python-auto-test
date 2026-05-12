# Scientific Calculator in Python

import math

print("Scientific Calculator")
print("Operations: +, -, *, /, sqrt, power, sin, cos, tan, log")

choice = input("Enter operation: ")

if choice in ["+", "-", "*", "/", "power"]:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "+":
        print("Result:", num1 + num2)

    elif choice == "-":
        print("Result:", num1 - num2)

    elif choice == "*":
        print("Result:", num1 * num2)

    elif choice == "/":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Cannot divide by zero")

    elif choice == "power":
        print("Result:", math.pow(num1, num2))

elif choice in ["sqrt", "sin", "cos", "tan", "log"]:
    num = float(input("Enter number: "))

    if choice == "sqrt":
        print("Result:", math.sqrt(num))

    elif choice == "sin":
        print("Result:", math.sin(math.radians(num)))

    elif choice == "cos":
        print("Result:", math.cos(math.radians(num)))

    elif choice == "tan":
        print("Result:", math.tan(math.radians(num)))

    elif choice == "log":
        print("Result:", math.log10(num))

else:
    print("Invalid operation")
