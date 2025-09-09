#Baha Imran
#100976804

#Question 5: GUI Development with Tkinter
#Create a simple GUI application with Tkinter that has:
#A label displaying "Enter Name:"
#A text entry box
#A button that, when clicked, displays "Hello, [name]!" in a message box

import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("GUI Application")

label = tk.Label(root, text="Enter Name:")
label.pack()

entry = tk.Entry(root)
entry.pack()

def display_message():
    name = entry.get()
    messagebox.showinfo("Message", f"Hello, {name}!")

button = tk.Button(root, text="Display Message", command=display_message)
button.pack()

root.mainloop()