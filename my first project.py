import operator
import math
history = []
while True:

    print("="*25)
    print("      CALCULATOR      ")
    print("="*25)
    print()
    print("""
    1. Addition (+)
    2. Subtraction (-)
    3. Multiplication (*)
    4. Division (/)
    5. Power (^)
    6. Square Root (√)
    7. Show History
    8. Exit""")
    print()
    print("="*25)
  
    try:
        user = int(input("Choose an option: "))

    except ValueError:
        print("Please select 1, 2, 3,4,5,6,7 or 8 only")
        continue


    def noob(op,para):           
        num1 = int(input("Enter your first number: "))
        num2 = int(input("Enter your second number: "))
        if op == operator.truediv:
            if num2 == 0:
                print("Cannot divide by zero")
                return    
        result = op(num1, num2)
        his = f"{num1} {para} {num2} = {result}"
        history.append(his)
        print(f"result: {result}")

    if user == 1:
        noob(operator.add, "+")
    elif user == 2:
        noob(operator.sub, "-")
    elif user == 3:
        noob(operator.mul, "*")
    elif user == 4:
        noob(operator.truediv, "/")
    elif user == 5:
        num1 = int(input("Enter your number: " ))
        power = int(input("Enter Power: "))
        result = num1 ** power
        his = f"{num1}**{power}={result}"
        history.append(his)
        print(f"result: {result}")
    elif user == 6:
        num1 = int(input("Enter your number: " ))
        if num1 < 0:
            print(f"√{num1} isn't possible")
        else:
            result = math.sqrt(num1)
            his = f"√{num1}={result}"
            history.append(his)
            print(f"result: {result}")
    elif user == 7:
        if len(history) == 0:
                print("No history found")
        else:
            for h in history:
                print(h)
    elif user == 8:
        print("Thank you for using our calculator")
        break
    else:
        print("Please select 1, 2, 3,4,5,6,7 or 8 only")


