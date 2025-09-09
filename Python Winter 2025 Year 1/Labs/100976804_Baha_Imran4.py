#100976804
#Baha Imran

class Person:
    def __init__(self, **kwargs):
        self.name = kwargs.get("name", "Unknown")
        self.age = kwargs.get("age", 0)
    

    def get_details(self):
        return f"Name: {self.name}, Age: {self.age}"
class Employee(Person):
    def __init__(self, name="Unknown", age=0, position="Unknown", salary=0.0):
        super().__init__(name=name, age=age)
        self.position = position
        self.salary = salary


    def get_details(self):
        return f"Name: {self.name}, Age: {self.age}, Position: {self.position}, Salary: {self.salary}"  
class RentalProperty:
    def calculate_rent(self, *args):
        if len(args) == 2:
            return args[0] + args[1]
        elif len(args) == 3:
            return args[0] + args[1] + args[2]
        elif len(args) < 2:
            return "At least two arguments required."
        elif len(args) > 3:
            return "Too many arguments provided."      
class Car:
    def move(self):
        return "The car accelerates and drives"
class Bicycle:
    def move(self):
        return "The bicycle pedals and moves."
def start_trip(obj):
    print(obj.move())

# Testing
john = Person(age=10)
print(john.get_details())

mary = Person(name="Mary")
print(mary.get_details())

smith = Person(name="Smith", age=55)
print(smith.get_details())

# Testing
jones = Employee("Jones Adam", 29, "Chief Executive Officer", 100_000_000)
print(jones.get_details())

# Testing
rent_obj = RentalProperty()
print(rent_obj.calculate_rent(700)) # Testing with one argument
print(rent_obj.calculate_rent(700, 200)) # Testing with two argument
print(rent_obj.calculate_rent(700, 200, 100)) # Testing with three argument
print(rent_obj.calculate_rent(700, 200, 100, 998)) # Testing with more than three argument

# Testing
ford = Car()
start_trip(ford) # Testing Car() instance

bic_obj = Bicycle()
start_trip(bic_obj) # Testing Bicycle instance
