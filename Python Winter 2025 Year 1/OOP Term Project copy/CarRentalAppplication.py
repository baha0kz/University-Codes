import tkinter as tk  # Importing tkinter for GUI
from tkinter import messagebox, PhotoImage  # Importing messagebox and PhotoImage for pop-up messages and images
import os  # Importing os to check if image files exist

# Defining the Vehicle class
class Vehicle:
    def __init__(self, vehicle_id, model, price_per_day, available=True, image_path=""):
        # Initializing vehicle details
        self.vehicle_id = vehicle_id
        self.model = model
        self.price_per_day = price_per_day
        self.available = available
        self.image_path = image_path

    def rent_vehicle(self):  # Function to rent a vehicle
        if self.available:
            self.available = False
            return True
        return False

    def return_vehicle(self):  # Function to return a vehicle
        self.available = True

# Defining the CarRentalSystem class
class CarRentalSystem:
    def __init__(self):  # Initializing rental system
        self.vehicles = []
        self.load_vehicles()

    def load_vehicles(self):  # Function to load vehicle data from file
        try:
            with open("vehicles.txt", "r") as file:
                for line in file:
                    row = line.strip().split(",")
                    image_path = row[4] if len(row) > 4 else ""
                    self.vehicles.append(Vehicle(row[0], row[1], float(row[2]), row[3] == 'True', image_path))
        except FileNotFoundError:
            messagebox.showerror("Error", "Vehicle file not found!")

    def save_vehicles(self):  # Function to save vehicle data to file
        with open("vehicles.txt", "w") as file:
            for v in self.vehicles:
                file.write(f"{v.vehicle_id},{v.model},{v.price_per_day},{v.available},{v.image_path}\n")

    def rent_vehicle(self, identifier):  # Function to rent a vehicle using ID or name
        for v in self.vehicles:
            if (v.vehicle_id == identifier or v.model.lower() == identifier.lower()) and v.rent_vehicle():
                self.save_vehicles()
                return True
        return False

    def return_vehicle(self, identifier):  # Function to return a rented vehicle
        for v in self.vehicles:
            if v.vehicle_id == identifier or v.model.lower() == identifier.lower():
                v.return_vehicle()
                self.save_vehicles()
                return True
        return False

# Defining the GUI class
class CarRentalGUI:
    def __init__(self, root, system):  # Initializing GUI
        self.root = root
        self.system = system
        self.root.title("Car Rental System")

        # Setting up window size and position
        window_width = 700
        window_height = 500
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        x_position = (screen_width - window_width) // 2
        y_position = (screen_height - window_height) // 2
        self.root.geometry(f"{window_width}x{window_height}+{x_position}+{y_position}")

        self.title_frame = tk.Frame(root)
        self.title_frame.pack(expand=True)

        try:  # Loading menu image
            original_image = PhotoImage(file="menu_image.png")
            self.menu_image = original_image.subsample(2, 2)
            image_label = tk.Label(self.title_frame, image=self.menu_image)
            image_label.pack()
        except Exception:
            tk.Label(self.title_frame, text="Error loading image").pack()

        # Creating continue button
        continue_button = tk.Button(self.title_frame, text="Click to Continue", command=self.show_main_menu,
                                    font=("Arial", 14, "bold"), bg="#A0A0A0", fg="black")
        continue_button.place(relx=0.5, rely=0.5, anchor="center")

    def show_main_menu(self):  # Function to show main menu
        self.title_frame.destroy()

        main_frame = tk.Frame(self.root)
        main_frame.pack(expand=True)

        tk.Label(main_frame, text="Click on a vehicle to view its image!", fg="blue").pack()

        # Creating list box for vehicles
        self.vehicle_listbox = tk.Listbox(main_frame, width=70, justify="center")
        self.vehicle_listbox.pack()
        self.vehicle_listbox.bind("<<ListboxSelect>>", self.display_vehicle_image)
        self.load_vehicle_list()

        entry_frame = tk.Frame(main_frame)
        entry_frame.pack(pady=5)
        tk.Label(entry_frame, text="Enter Vehicle ID or Name").grid(row=0, column=0)
        self.vehicle_entry = tk.Entry(entry_frame)
        self.vehicle_entry.grid(row=0, column=1)

        button_frame = tk.Frame(main_frame)
        button_frame.pack(pady=5)
        tk.Button(button_frame, text="Rent Vehicle", command=self.rent_vehicle, bg="#A0A0A0", fg="black").grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Return Vehicle", command=self.return_vehicle, bg="#A0A0A0", fg="black").grid(row=0, column=1, padx=5)

        self.image_label = tk.Label(main_frame)
        self.image_label.pack(pady=5)

    def load_vehicle_list(self):  # Function to load vehicle list
        self.vehicle_listbox.delete(0, tk.END)
        for v in self.system.vehicles:
            status = "Available" if v.available else "Rented"
            color = "green" if v.available else "red"
            self.vehicle_listbox.insert(tk.END, f"ID: {v.vehicle_id} | {v.model} | ${v.price_per_day}/day | {status}")
            self.vehicle_listbox.itemconfig(tk.END, {'fg': color})

    def rent_vehicle(self):  # Function to rent a selected vehicle
        identifier = self.vehicle_entry.get()
        if self.system.rent_vehicle(identifier):
            messagebox.showinfo("Success", "Vehicle rented successfully!")
            self.load_vehicle_list()
        else:
            messagebox.showerror("Error", "Vehicle not available or invalid ID/Name.")

    def return_vehicle(self):  # Function to return a rented vehicle
        identifier = self.vehicle_entry.get()
        if self.system.return_vehicle(identifier):
            messagebox.showinfo("Success", "Vehicle returned successfully!")
            self.load_vehicle_list()
        else:
            messagebox.showerror("Error", "Invalid Vehicle ID/Name.")

    def display_vehicle_image(self, event):  # Function to display vehicle image
        selected_index = self.vehicle_listbox.curselection()
        if selected_index:
            vehicle = self.system.vehicles[selected_index[0]]
            if os.path.exists(vehicle.image_path):
                self.vehicle_image = PhotoImage(file=vehicle.image_path).subsample(2, 2)
                self.image_label.config(image=self.vehicle_image)
            else:
                self.image_label.config(image="", text="No Image Available")

# Defining the main application class
class CarRentalApp:
    def __init__(self):  # Initializing application
        self.root = tk.Tk()
        self.system = CarRentalSystem()
        self.gui = CarRentalGUI(self.root, self.system)

    def run(self):  # Running the application
        self.root.mainloop()

if __name__ == "__main__":  # Running the program
    app = CarRentalApp()
    app.run()
