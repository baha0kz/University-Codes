class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def start_engine(self):
        print(f"{self.make} {self.model} is starting the engine")

my_car = Car("Honda", "Civic")
my_car.start_engine()


#############################################################
class Example:
    def __init__(self, value):
        self.value = value
#class attributes are shared by all instances and defined directly in class body
    class_attribute = "Shared"

obj1 = Example(10)
obj2 = Example(20)
print(obj1.value, obj2.value)
print(obj1.class_attribute, obj2.class_attribute)
Example.class_attribute = "Updated"
print(obj1.class_attribute, obj2.class_attribute)

class Car:
    def __init__(self, brand, model):
        self.make = make
        self.model = model

class Example:
    @staticmethod
    def method():
        print("This is a static method")
print(Example.method())

class Mathutils:
    @staticmethod
    def add(a, b):
        return a + b
    
    @classmethod
    def info(cls):
        #LOOK AT SLIDES FOR MORE INFO
        #CLS REFERS TO THE CLASS ITSELF
