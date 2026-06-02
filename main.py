a = float(input("Enter a number: "))

def addition(s1, s2):
    total = s1 + s2
    print(total)
    return total

def subtraction(s1, s2):
    subtract = s1 - s2
    print(subtract)
    return subtract

def multiplication(s1, s2):
    multiply = s1 * s2
    print(multiply)
    return multiply

def division(s1, s2):
    divide = s1 / s2
    print(divide)
    return divide

def mod(s1, s2):
    remainder = s1 % s2
    print(remainder)
    return remainder

while True:
    b = float(input("Enter the second number: "))

    choice = input("+,-,*,/ ,%, q exit: ")

    if choice == "q":
        print("Exit..")
        break
    elif choice == "+":
        a = addition(a, b)
    elif choice == "-":
        a = subtraction(a, b)
    elif choice == "*":
        a = multiplication(a, b)
    elif choice == "/":
        if b == 0:
            print("Cannot divide by zero")
        else:
            a = division(a, b)
    elif choice == "%":
        a = mod(a, b)
    else:
        print("Invalid selection")