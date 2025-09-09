
# Exercise 1
# class Dog:
#     def __init__(self, name, breed):

#         self.name = name
#         self.breed = breed

#     def bark(self):
#         print(f"{self.name} says woof!")

# dog1 = Dog("Buddy", "Golden Retriever")
# dog1.bark()




# Exercise 2
class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

adding = Calculator()
subtracting = Calculator()
print(adding.add(5, 3))
print(subtracting.subtract(5, 3))