#Baha Imran
#100976804

import tkinter as tk
class CalculatorTkinter:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Calculator Program")
        self.create_widgets()
        self.root.mainloop()
    root = tk.Tk()
    root.title("Calculator Program")

    label = tk.Label(root, text="Number 1")
    label.pack()
    num_1_var = tk.IntVar()
    entry1 = tk.Entry(root, textvariable=num_1_var)
    entry1.pack()

    label2 = tk.Label(root, text="Number 2")
    label2.pack()
    num_2_var = tk.IntVar()
    entry2 = tk.Entry(root, textvariable=num_2_var)
    entry2.pack()

    additionbuttom = tk.Button(root, text="Addition", command=lambda: print(num_1_var.get() + num_2_var.get()))
    additionbuttom.pack()
    subtractionbuttom = tk.Button(root, text="Subtraction", command=lambda: print(num_1_var.get() - num_2_var.get()))
    subtractionbuttom.pack()

    result_label = tk.Label(root, text="Result: ")
    result_label.pack()

    root.mainloop()

    def handle_operation(self, operation):
        result = operation(self.num_1_var.get(), self.num_2_var.get())
        print(result)
        self.result_label.config(text=f"Result: {result}") 
