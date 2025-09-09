import tkinter as tk

root = tk.Tk() #root is main window
root.title("Car Rental System") #title of the window (we put this above loop and under window creation)

def on_button_click():
#    print("Button clicked!") #print statement to check if the button is clicked
    button.config(text="button clicked") #config is used to change the properties of the widget (we change the text of the button to "button clicked")

label = tk.Label(root, text="Vehicle ID") #label is used to display text or image on the screen (we pass root because it is parent to the label)
label.grid(row=0, column=0) #grid is used to place the label in the window
#added row and column to specify the position of the label in the window

print(label.config().keys()) #config is used to change the properties of the widget (we print the keys of the label which is basically all the commands for configuring the label)

button = tk.Button(root, text="Rent Vehicle", command=on_button_click) #button used to perform an action when clicked (we pass root because it is parent to the button)
#added the text="Rent Vehicle" to name the button
#added command=on_button_click to call the function when the button is clicked

button.grid(row=0, column=1) #grid is used to place the button in the window
#added row and column to specify the position of the button in the window

root.mainloop() #mainloop is an infinite loop used to run the application, wait for an event to occur and process the event till the window is not closed. As soon as the window is closed, the mainloop ends.
