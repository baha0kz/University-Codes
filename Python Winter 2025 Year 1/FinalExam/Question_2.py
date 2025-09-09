#Baha Imran
#100976804
#Question 2: Abstract Classes & Polymorphism
#Implement an abstract class Shape with subclasses Circle and Triangle. Define an abstract method area(), and implement it in each subclass

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
        
    def area(self):
        return 0.5 * self.base * self.height

circle = Circle(5)
print(circle.area())

triangle = Triangle(3, 4)
print(triangle.area())