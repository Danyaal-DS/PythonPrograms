#Functions
#A function is a block of code that performs a specific task
#1) Function definition (func def with functionality)
#2) Function call (to perform task)
def calculate_cube(x):
    cube = int(x*x*x)
    print(f"\nCube is {cube}")

def calculate_square(x):
    square = int(x*x)
    print(f"\nSquare is {square}")

num = int(input("Enter your number: "))
calculate_square(num)
calculate_cube(num)
