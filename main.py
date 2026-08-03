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

operation ={ "+"  : add, "-" : subtract, "*" : multiply, "/" : divide}



def calculator():
    continue_calculation = True
    num1 = float(input("What's the first number? :"))

    while continue_calculation:

        for key in operation:
            print(key)
        op = input("Pick an operation? :")
        num2 = float(input("What's the second number? : "))

        output = operation[op](num1, num2)

        print(f"{num1} {op} {num2} = {output}")

        resp = input(f"Type 'y' to continue calculating with {output} , or type 'n' to start a new calculation.")
        if resp == 'y':
            num1 = output

        elif resp == "n":
            continue_calculation = False
            print("\n *20")
            calculator()

calculator()