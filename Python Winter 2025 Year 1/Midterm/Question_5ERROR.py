#Baha Imran
#100976804
#Question 5: Multiple Inheritance & Method Resolution Order

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_Info(self):
        return f"Name: {self.name}, Age: {self.age}"

class Employee(Person):
    def __init__(self, name, age, employee_id):
        super().__init__(name, age)
        self.employee_id = employee_id

    def get_info(self):
        return f"Name: {self.name}, Age: {self.age}, Employee ID: {self.employee_id}"
class Manager(Employee):
    def __init__(self, name, age, department):
        super().__init__(name, age)
        self.department = department

    def get_info(self):
        return f"Name: {self.name}, Age: {self.age}, Department: {self.department}"


m = Manager("Alice", 35, "E123", "HR" )
m.get_info()






##Baha Imran
#100976804
#Question 6: Composition vs Inheritance

# class Engine:
#     def __init__(self, horsepower, type):
#         self.horsepower = horsepower
#         self.type = type
    
# class Car:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year
#     def engine(self, engine):
#         self.engine = engine

#     def get_car_info(self):
#         return f"Brand: {self.brand}, Model: {self.model}, Year: {self.year}, Horsepower: {self.engine.horsepower}, Type: {self.engine.type}"
    
# engine = Engine(200, "Electric")
# car = Car("Tesla", "Model S", engine)
# car.get_car_info()