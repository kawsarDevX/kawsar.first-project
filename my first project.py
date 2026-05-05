
def add(a,b):
    return a + b

def sub(a,b):
    return a - b

def multiply(a,b):
    return a * b

def divide(a,b):
    return a / b

while True:
    num1 = float(input("Enter your first number :"))
    num2 = float(input("Enter your second number :"))

    op = input("chose + - * / :")

    if op == "+":
        print(add(num1,num2))
    elif op == "-":
        print(sub(num1,num2))
    elif op == "*":
        print(multiply(num1,num2))
    elif op == "/":
        if num2 == 0:
            print("Cannot divide")
        else:
            print(divide(num1,num2))
    else:
        print("Invalid operator")

    again = input("Do you want to continue? (y/n): ").lower()

    if again != "y":
        print("Thank you for using our calculator")
        break        

