#100976804
#Baha Imran

class Vehicle:

    total_seats = 5

    def __init__(self, model, manufacturer):
        self.model = model
        self.manufacturer = manufacturer
        self.occupied_seats = 0
        self.occupying_seats = []
        print(f"Model: {self.model}, Manufacturer: {self.manufacturer}")

    def get_free_seats(self):
        return self.total_seats - self.occupied_seats
   
    def occupy_seat(self, name):
        if self.get_free_seats() > 0:
            self.occupying_seats.append(name)
            self.occupied_seats += 1

    def unoccupy_seat(self):
        if len(self.occupying_seats) >= 1:
            self.occupying_seats.pop()
            self.occupied_seats -= 1

    def clear_all_seats(self):
        del self.occupying_seats
        self.occupied_seats = 0
    

ford = Vehicle("Ford V1", "Ford")
print(ford.get_free_seats())
ford.occupy_seat("Sandra")
ford.occupy_seat("Paul")
print(ford.get_free_seats())

ford.unoccupy_seat()
print(ford.get_free_seats())

# Testing list clearing
ford.occupy_seat("John")
print(ford.get_free_seats())
ford.clear_all_seats()
print(ford.get_free_seats())