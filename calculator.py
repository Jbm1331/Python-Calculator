def add(x, y):
    return x + y

def sub(x, y):
    return x - y

def mul(x, y):
    return x * y

def div(x, y):
    return x / y

op = 0
ans = 0

print("--Simple Python Calculator--")
while True:
    op = input("What operation would you like to use?\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n")

    x = int(input("Enter first number: "))
    y = int(input("Enter second number: "))

    if op == "1":
        ans = add(x, y)
        print(f'Your answer is: {ans}')
    elif op == "2":
        ans = sub(x, y)
        print(f'Your answer is: {ans}')
    elif op == "3":
        ans = mul(x, y)
        print(f'Your answer is: {ans}')
    elif op == "4":
        if y != 0:
            ans = div(x, y)
            print(f'Your answer is: {ans}')
        else:
            print("Error! Cannot divide by zero!")
    else:
        print("Invalid operation")