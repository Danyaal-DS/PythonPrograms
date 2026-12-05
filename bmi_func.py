def bmi(wg, ht):
    bmi = wg/(ht*ht)
    print("Your BMI is: ", bmi)


print("====This is BMI program====")
we = float(input("Enter weight in kg:"))
hi = float(input("Enter height in m:"))
bmi(we,hi)