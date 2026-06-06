import tkinter as tk
from tkinter import messagebox  
def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        result = num1 + num2
        messagebox.showinfo("Result", f"The sum is: {result}")
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")
root = tk.Tk()
root.title("Simple Calculator")
label1 = tk.Label(root, text="Enter first number:")
label1.pack()
entry1 = tk.Entry(root)
entry1.pack()
label2 = tk.Label(root, text="Enter second number:")    
label2.pack()
entry2 = tk.Entry(root)
entry2.pack()
calculate_button = tk.Button(root, text="Calculate", command=calculate) 
calculate_button.pack()
root.mainloop()
