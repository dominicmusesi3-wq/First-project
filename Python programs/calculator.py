num1 = int(input("Enter num1: "))

op = input("Choose operation(+, /, *, -)")

num2 = int(input("Enter num2: "))

if op == '+':
    result = num1 + num2
    print("The sum is:", result)
elif op == '-':
    result =  num1 - num2
    print(result)
elif op == '*':
    result = num1 * num2
    print(result)
elif op == '/':
    result = num1 / num2
    print(result)
else:
    print("Invalid operation!")

    