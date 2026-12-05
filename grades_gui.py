import tkinter as tk

def calculate_grade():
    marks = float(entry.get())

    if marks <= 100:
        if marks >= 90:
            result.config(text="Your grade is A")
        elif marks >= 75:
            result.config(text="Your grade is B+")
        elif marks >= 70:
            result.config(text="Your grade is B")
        elif marks >= 65:
            result.config(text="Your grade is B-")
        elif marks >= 50:
            result.config(text="Your grade is C")
        else:
            result.config(text="Your grade is F")
    else:
        result.config(text="Marks must be ≤ 100")

root = tk.Tk()
root.title("Student Grades Calculator")

label = tk.Label(root, text="Enter your marks:")
label.pack()

entry = tk.Entry(root)
entry.pack()

button = tk.Button(root, text="Calculate Grade", command=calculate_grade)
button.pack()

result = tk.Label(root, text="")
result.pack()

root.mainloop()