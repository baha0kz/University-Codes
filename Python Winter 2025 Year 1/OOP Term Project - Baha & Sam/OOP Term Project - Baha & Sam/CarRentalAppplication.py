import tkinter as tk  
from tkinter import messagebox, PhotoImage  
import os  
from abc import ABC, abstractmethod

# Abstract Vehicle class
class Vehicle(ABC):
    def __init__(self, vehicle_id, model, price_per_day, available=True, image_path=""):
        self.vehicle_id = vehicle_id
        self.model = model
        self.price_per_day = price_per_day
        self.available = available
        self.image_path = image_path
    
    def rent_vehicle(self):
        if self.available:
            self.available = False
            return True
        return False

    def return_vehicle(self):
        self.available = True

    @abstractmethod
    def get_vehicle_type(self):
        pass  

# Derived Car class
class Car(Vehicle):
    def get_vehicle_type(self):
        return "Car"

# Derived Bike class
class Bike(Vehicle):
    def get_vehicle_type(self):
        return "Bike"

class CarRentalSystem:
    def __init__(self):
        self.vehicles = []
        self.load_vehicles()

    def load_vehicles(self):
        try:
            with open("vehicles.txt", "r") as file:
                for line in file:
                    row = line.strip().split(",")
                    vehicle_type = row[5] if len(row) > 5 else "Car"
                    image_path = row[4] if len(row) > 4 else ""
                    if vehicle_type == "Car":
                        self.vehicles.append(Car(row[0], row[1], float(row[2]), row[3] == 'True', image_path))
                    elif vehicle_type == "Bike":
                        self.vehicles.append(Bike(row[0], row[1], float(row[2]), row[3] == 'True', image_path))
        except FileNotFoundError:
            messagebox.showerror("Error", "Vehicle file not found!")
            print("Error: vehicles.txt not found. Please ensure the file exists.")

    def save_vehicles(self):
        with open("vehicles.txt", "w") as file:
            for v in self.vehicles:
                file.write(f"{v.vehicle_id},{v.model},{v.price_per_day},{v.available},{v.image_path},{v.get_vehicle_type()}\n")

    def rent_vehicle(self, identifier):
        for v in self.vehicles:
            if (v.vehicle_id == identifier or v.model.lower() == identifier.lower()) and v.rent_vehicle():
                self.save_vehicles()
                return True
        return False

    def return_vehicle(self, identifier):
        for v in self.vehicles:
            if v.vehicle_id == identifier or v.model.lower() == identifier.lower():
                v.return_vehicle()
                self.save_vehicles()
                return True
        return False

class CarRentalGUI:
    def __init__(self, root, system):
        self.root = root
        self.system = system
        self.root.title("Car Rental System")

        self.title_frame = tk.Frame(root)
        self.title_frame.pack(expand=True)

        try:
            original_image = PhotoImage(file="menu_image.png")
            self.menu_image = original_image.subsample(2, 2)
            image_label = tk.Label(self.title_frame, image=self.menu_image)
            image_label.pack()
        except Exception:
            tk.Label(self.title_frame, text="Error loading image").pack()

        continue_button = tk.Button(self.title_frame, text="Click to Continue", command=self.show_main_menu,
                                    font=("Arial", 14, "bold"), bg="#A0A0A0", fg="black")
        continue_button.pack(pady=10)

    def show_main_menu(self):
        self.title_frame.destroy()
        
        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(expand=True)

        tk.Label(self.main_frame, text="Enter Vehicle ID or Name:").pack()
        self.vehicle_entry = tk.Entry(self.main_frame)
        self.vehicle_entry.pack()

        rent_button = tk.Button(self.main_frame, text="Rent Vehicle", command=self.rent_vehicle)
        rent_button.pack(pady=5)
        
        return_button = tk.Button(self.main_frame, text="Return Vehicle", command=self.return_vehicle)
        return_button.pack(pady=5)

        tk.Label(self.main_frame, text="Click on a vehicle to view its image!", fg="blue").pack()

        self.vehicle_listbox = tk.Listbox(self.main_frame, width=70, justify="center")
        self.vehicle_listbox.pack()
        self.vehicle_listbox.bind("<<ListboxSelect>>", self.display_vehicle_image)
        self.load_vehicle_list()

        self.image_label = tk.Label(self.main_frame)
        self.image_label.pack(pady=5)

    def load_vehicle_list(self):
        self.vehicle_listbox.delete(0, tk.END)
        for v in self.system.vehicles:
            status = "Available" if v.available else "Rented"
            color = "green" if v.available else "red"
            self.vehicle_listbox.insert(tk.END, f"ID: {v.vehicle_id} | {v.model} | {v.get_vehicle_type()} | ${v.price_per_day}/day | {status}")
            self.vehicle_listbox.itemconfig(tk.END, {'fg': color})

    def rent_vehicle(self):
        identifier = self.vehicle_entry.get()
        print(f"Enter Vehicle ID or Name: {identifier}")
    
        if self.system.rent_vehicle(identifier):
            messagebox.showinfo("Success", "Vehicle rented successfully!")
            print(f"Vehicle rented successfully!")
        else:
            messagebox.showerror("Error", "Vehicle not available or not found!")
            print(f"Vehicle not available or not found!")
        self.load_vehicle_list()

    def return_vehicle(self):
        identifier = self.vehicle_entry.get()
        print(f"Enter Vehicle ID or Name: {identifier}")
        if self.system.return_vehicle(identifier):
            messagebox.showinfo("Success", "Vehicle returned successfully!")
            print(f"Vehicle returned successfully!")
        else:
            messagebox.showerror("Error", "Vehicle not found or already returned!")
            print(f"Vehicle not found or already returned!")
        self.load_vehicle_list()

    def display_vehicle_image(self, event):
        selected_index = self.vehicle_listbox.curselection()
        if selected_index:
            selected_text = self.vehicle_listbox.get(selected_index[0])
            vehicle_id = selected_text.split("|")[0].strip().split(":")[1].strip()
            vehicle = next((v for v in self.system.vehicles if v.vehicle_id == vehicle_id), None)

            if vehicle and os.path.exists(vehicle.image_path):
                self.vehicle_image = PhotoImage(file=vehicle.image_path).subsample(2, 2)
                self.image_label.config(image=self.vehicle_image, text="")
            else:
                self.image_label.config(image="", text=f"No Image for {vehicle.get_vehicle_type()}")
        else:
            self.image_label.config(image="", text="No Vehicle Selected")

class CarRentalApp:
    def __init__(self):
        self.root = tk.Tk()
        self.system = CarRentalSystem()
        self.gui = CarRentalGUI(self.root, self.system)

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = CarRentalApp()
    app.run()
