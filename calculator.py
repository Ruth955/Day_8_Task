# calculator.py

def main():
    print("Simple Calculator")

    try:
        num1 = float(input("Enter the first number: "))
        operator = input("Enter an operator (+, -, *, /, %, **): ")
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    if operator == '+':
        result = num1 + num2
    elif operator == '-':
        result = num1 - num2
    elif operator == '*':
        result = num1 * num2
    elif operator == '/':
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
            return
        result = num1 / num2
    elif operator == '%':
        result = num1 % num2
    elif operator == '**':
        result = num1 ** num2
    else:
        print("Invalid operator.")
        return

    print(f"{num1} {operator} {num2} = {result}")

if __name__ == "__main__":
    main()
