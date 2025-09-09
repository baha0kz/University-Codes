# class ClassName:

#     def __init__(self, arg1, arg2):
#         self.arg1 = arg1
#         self.arg2 = arg2

class Car:

    def __init__(self, make, model, colour):
        self.make = make
        self.model = model
        self.colour = colour

    def drive(self):
        print(f"{self.make} {self.model} is driving")

    def stop(self):
        print(f"{self.make} {self.model} is stopping")


my_car = Car("Honda", "Civic", "Red")

my_car.drive()
my_car.stop()

your_car = Car("BMW", "S3", "Blue")