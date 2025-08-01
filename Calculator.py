# ask users to input the first numbers 
num1 = float(input("Enter first number: "))
# ask users to input the second number
num2 = float(input("Enter second number: "))
# ask users to input the operation they want to perform
operation = input("Enter operation (+, -, *, /): ")
#add the two numbers
if operation == '+':
    result = num1 + num2
    print(f" {num1} +{num2}= {result}")
#subtract the two numbers
elif operation == '-':
    result = num1 - num2
    print(f" {num1} - {num2} = {result}")
#multiply the two numbers
elif operation == '*':
    result = num1 * num2
    print(f" {num1} * {num2} = {result}")
#divide the two numbers
elif operation == '/':
        result = num1 / num2
        print(f" {num1} / {num2} = {result}")



