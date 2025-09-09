#Baha Imran
#100976804
#Question 3: Operator Overloading

#Create a class Vector that supports addition (+), subtraction (-), and dot product (*). Ensure proper handling of incompatible operations

class Vector:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def __add__(self, other):
        if isinstance(other, Vector):
            return Vector(self.num1 + other.num1, self.num2 + other.num2)

    def __sub__(self, other):
        if isinstance(other, Vector):
            return Vector(self.num1 - other.num1, self.num2 - other.num2)
        
    def __mul__(self, other):
        if isinstance(other, Vector):
            return self.num1 * other.num1 + self.num2 * other.num2    
        
    def __str__(self):
        return f"({self.num1}, {self.num2})"

vector1 = Vector(1, 2)
vector2 = Vector(3, 4)
print(vector1 + vector2)
print(vector1 - vector2)
print(vector1 * vector2)