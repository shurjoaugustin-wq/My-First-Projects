# Simple Python Calculator

num1 = float(input("Enter first number: "))
sign = input("Choose your sign (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if sign == "+":
    print("Result:", num1 + num2)
elif sign == "-":
    print("Result:", num1 - num2)
elif sign == "*":
    print("Result:", num1 * num2)
elif sign == "/":
    print("Result:", num1 / num2)
else:
    print("Wrong sign!")
