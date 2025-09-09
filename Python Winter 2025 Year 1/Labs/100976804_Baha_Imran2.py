# 100976804
# Baha Imran

class Car:
    max_speed = 120
    def __init__(self, make, model, year, price, mileage):
        self.make = make
        self.model = model
        self.year = year
        self.mileage = mileage
        self.price = price

    def __str__(self):
        return f"Make: {self.make}, Model: {self.model}, Year: {self.year}, Mileage: {self.mileage} miles, Price: ${self.price}"

    def get_model(self):
        return self.model
    
    def set_model(self, new_model):
        self.model = new_model
    
    def set_price(self,new_price):
        if new_price <= 0:
            print("Invalid price")
        else:
            self.price = new_price
    
    def get_mileage(self):
        return self.mileage
    
    def get_max_speed():
        return Car.max_speed
    
    @staticmethod
    def calculate_age(year_of_manufacture):
        return 2025 - year_of_manufacture
    


## Testing
ford = Car("Ford", "V2", 2025, 97000, 200)
print(ford)

print(ford.get_model())

ford.set_model("V20")

print(ford.get_model())

ford.set_price(20000)
print(ford)

print(ford.get_mileage())

print(Car.max_speed)
print(Car.get_max_speed()) # Calling class method

print(Car.calculate_age(1998)) # CalLing static method