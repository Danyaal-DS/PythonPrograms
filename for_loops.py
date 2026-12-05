vae = int(input("Enter number: "))
for i in range(3):
    print(vae)
    
for i in range(2,11,2):
    print(f"{vae} * {i} = {vae*i}")
    
for i in range(100,9,-10):
    print(i)

name = input("\nEnter language name: ")
for i in name:
    print(i)

#Nested for-loop
for i in range(5):
    print(f"value of i is {i}")
    for j in range(3):
        print(f"value of j is {j}")

print("\n\n\n\n\n\n")

for i in range(2,11):
    print(f"======Table of Number: {i}======")
    for j in range(1,11):
        print(f"{i} * {j} = {i*j}")
