import tkinter as tk
from tkinter import ttk
#Note: ttk is used to create themed widgets (we are importing ttk from tkinter)


#Note: grid is used to place the thing in the thing

root = tk.Tk() #root is main window
root.title("Car Rental System") #title of the window (we put this above loop and under window creation)

def add_to_list(event=None): #add event=None as a default argument to the function to avoid error when using return key
    text = entry.get()
    if text:    #if the user has entered something
        text_list.insert(tk.END, text) #we are getting the text from the entry and adding it to the list (tk.END is used to add the text to the end of the list)
        entry.delete(0, tk.END) #we are deleting the text from the entry after adding it to the list (0 means begining, tk.END means end)

root.columnconfigure(0, weight=1) #columnconfigure is used to configure the column (0 is the column number, weight=1 is used to make the column expandable)
root.columnconfigure(1, weight=3) #this sets the weight for the second frame to 1 (making this resizable the same as first frame)
#Note: weight is used to specify how much space the column should take up when the window is resized (in this case, the first column will take up 1/4 of the space and the second column will take up 3/4 of the space)
root.rowconfigure(0, weight=1) #rowconfigure is used to configure the row (0 is the row number, weight=1 is used to make the row expandable)

frame = ttk.Frame(root) #frame is used to group and organize other widgets (we pass root because it is parent to the frame)
frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10) # (nsew is used to make the frame expandable),  padx and pady are used to add spacing around the frame

frame.columnconfigure(0, weight=1) 
frame.rowconfigure(1, weight=1)

entry = ttk.Entry(frame) #entry is used to take input from the user (we pass frame we are grouping the widgets)
entry.grid(row=0, column=0, sticky="ew") #sticky="ew" is used to make the entry expand horizontally

entry.bind("<Return>", add_to_list) #bind is used to bind an event with a function (we are binding the enter key with the function add_to_list)
#add lambda event: add_to_list() as a parameter (lambda is used to create an anonymous function, we are passing the event to the function add_to_list) (lambda is used to fix one line functions that give an error)


entry_button = ttk.Button(frame, text="Enter", command=add_to_list) #button used to perform an action when clicked
#added command=add_to_list to call the function when the button is clicked

entry_button.grid(row=0, column=1) 

text_list = tk.Listbox(frame) #listbox is used to display a list of items 
text_list.grid(row=1, column=0, columnspan=2, sticky="nsew")
 #sticky="ew" is used to make the listbox expand horizontally (east and west)
 #columnspan is used to specify the number of columns the widget should span across



frame2 = tk.Frame(root) #frame is used to group and organize other widgets (we pass root because it is parent to the frame)
frame2.grid(row=0, column=1, sticky="nsew") # (nsew is used to make the frame expandable) 
#change the column number to 1 for second frame


frame2.columnconfigure(0, weight=1) 
frame2.rowconfigure(1, weight=1)

entry = tk.Entry(frame2) #entry is used to take input from the user (we pass frame we are grouping the widgets)
entry.grid(row=0, column=0, sticky="ew") #sticky="ew" is used to make the entry expand horizontally

entry.bind("<Return>", add_to_list) #bind is used to bind an event with a function (we are binding the enter key with the function add_to_list)
#add lambda event: add_to_list() as a parameter (lambda is used to create an anonymous function, we are passing the event to the function add_to_list) (lambda is used to fix one line functions that give an error)


entry_button = tk.Button(frame2, text="Enter", command=add_to_list) #button used to perform an action when clicked
#added command=add_to_list to call the function when the button is clicked

entry_button.grid(row=0, column=1) 

text_list = tk.Listbox(frame2) #listbox is used to display a list of items 
text_list.grid(row=1, column=0, columnspan=2, sticky="nsew")
 #sticky="ew" is used to make the listbox expand horizontally (east and west)
 #columnspan is used to specify the number of columns the widget should span across




root.mainloop() #mainloop is an infinite loop used to run the application, wait for an event to occur and process the event till the window is not closed. As soon as the window is closed, the mainloop ends.
