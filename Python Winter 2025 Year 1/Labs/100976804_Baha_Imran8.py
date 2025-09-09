#Baha Imran
#100976804

import tkinter as tk

class CalculatorTkinter:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Calculator Program")
        self.create_widgets()
        self.root.mainloop()

    def create_widgets(self):
        self.label = tk.Label(self.root, text="Number 1")
        self.label.pack()
        self.num_1_var = tk.IntVar()
        self.entry1 = tk.Entry(self.root, textvariable=self.num_1_var)
        self.entry1.pack()

        self.label2 = tk.Label(self.root, text="Number 2")
        self.label2.pack()
        self.num_2_var = tk.IntVar()
        self.entry2 = tk.Entry(self.root, textvariable=self.num_2_var)
        self.entry2.pack()

        self.result_label = tk.Label(self.root, text="Result: ")
        self.result_label.pack()
        
        self.addition_button = tk.Button(self.root, text="Addition", command=lambda: self.handle_operation(lambda x, y: x + y))
        self.addition_button.pack()
        self.subtraction_button = tk.Button(self.root, text="Subtraction", command=lambda: self.handle_operation(lambda x, y: x - y))
        self.subtraction_button.pack()

    def handle_operation(self, operation):
        result = operation(self.num_1_var.get(), self.num_2_var.get())
        print(result)
        self.result_label.config(text=f"Result: {result}")

# Testing your program
calc_kernel = CalculatorTkinter()
# root was made an "instance attibute"
calc_kernel.root.mainloop()
