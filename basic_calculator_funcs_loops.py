# Simple Python Calculator
def add(x, y): return x + y
def subtract(x, y): return x - y
def multiply(x, y): return x * y
def divide(x, y): return x / y if y != 0 else "Error!"
def square(x): return x ** 2
def cube(x): return x ** 3

# Main loop
while True:
    print("\n1.Sum, 2.Diff, 3.Prod, 4.Div, 5.Square, 6.Cube")
    choice = input("Select (1-6): ")
    if choice in ('1', '2', '3', '4'):
        n1 = float(input("Num 1: ")); n2 = float(input("Num 2: "))
        if choice == '1': print(add(n1, n2))
        elif choice == '2': print(subtract(n1, n2))
        elif choice == '3': print(multiply(n1, n2))
        elif choice == '4': print(divide(n1, n2))
    elif choice in ('5', '6'):
        n = float(input("Number: "))
        print(square(n) if choice == '5' else cube(n))
    else: print("Invalid Choice")
    if input("Again? (y/n): ").lower() == 'n': break