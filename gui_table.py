import tkinter as tk

def generate_table():
    n = int(entry.get())
    result.delete("1.0", tk.END)
    
    for i in range(1, 11):
        result.insert(tk.END, f"{n} * {i} = {n*i}\n")

root = tk.Tk()
root.title("Multiplication Table")

label = tk.Label(root, text="Enter your number:")
label.pack()

entry = tk.Entry(root)
entry.pack()

button = tk.Button(root, text="Generate Table", command=generate_table)
button.pack()

result = tk.Text(root, height=10, width=20)
result.pack()

root.mainloop()