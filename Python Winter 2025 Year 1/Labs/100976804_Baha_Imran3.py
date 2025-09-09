# 100976804
# Baha Imran

class ElectricVehicle:
    total_robots_made = 0
    def __init__(self, cost, battery_life, production_year, manufacturer, model_number):
        self.__cost = cost
        self._battery_life = battery_life
        self.production_year = production_year
        self.manufacturer = manufacturer
        self.model_number = model_number
    def __str__(self):
        return f"Cost: {self.__cost}, Manufactuer: {self.manufacturer}, ModelNumber: {self.model_number}"

    def get_battery_life(self):
        return self._battery_life
    def set_cost(self, new_cost):
        self.__cost = new_cost

    def reset_robot(self):
        self.__cost = None
        self._battery_life = None
        self.production_year = None
        self.manufacturer = None
        self.model_number = None

class CompanyVehicle(ElectricVehicle):
    def __init__(self, cost, battery_life, production_year, manufacturer, model_number):
        super().__init__(cost, battery_life, production_year, manufacturer, model_number)
        

    def set_cost(self, new_cost):
        if new_cost > 5000:
            self._CompanyVehicle_cost = new_cost




# Testing creation
vehicle1 = CompanyVehicle(20000, 90.5, 2020, "‹InsertCompanyName>", "Y7")

print(vehicle1.get_battery_life())
print(vehicle1) # Get cost from _str_
vehicle1.set_cost(4000) # Calling with value ‹ 5001 (nothing happens)

print(vehicle1) # Get cost from _str_
vehicle1.set_cost(97000) # Calling with value › 5000

print(vehicle1._CompanyVehicle_cost) # Get cost from NameWrangled object attribute

vehicle1.reset_robot() # Reset method
print(vehicle1) # Get cost from _str_ after resetting
print(vehicle1.get_battery_life())