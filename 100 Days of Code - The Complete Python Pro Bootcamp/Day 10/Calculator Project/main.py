import art
print(art.logo)

def add(n1, n2):
    return n1 + n2
def subtract(n1, n2):
    return n1 - n2
def multiply(n1, n2):
    return n1 * n2
def divide(n1, n2):
    return n1 / n2

def calculate(first_number, second_number, operator):
    if operator == "+":
        return add(first_number, second_number)
    elif operator == "-":
        return subtract(first_number, second_number)
    elif operator == "*":
        return multiply(first_number, second_number)
    elif operator == "/":
        return divide(first_number, second_number)
    else:
        return "Invalid operator"

def restart():
        print(" \n "*100)
        print(art.logo)
        calculator()

def calculator():
    calculate_again = True
    output = ""
    while calculate_again:
        if output=="":
            first_number = float(input("What is the first number? "))
        else:
            first_number = output
        operator = input(" + \n - \n * \n / \n Pick an operation: ")
        second_number = float(input("What is the second number? "))
        output=calculate(first_number, second_number, operator)
        print(output)
        enter_again=input(f"Type 'y' to continue calculating with {output}, or type 'n' to start a new calculation: ")
        if enter_again == "n":
            calculate_again=False
            restart()

calculator()



