#Prompts user to enter two numbers
a = int(input("Enter a number:"))
b = int(input("Enter another number:"))

#Defines a function that takes in two numbers and returns their sum
def add(a, b):
    return a + b
#Prints the sum of the two numbers by calling the function
print("The sum of", a, "and", b, "is", add(a, b))
#Defines a function that takes in two numbers and returns their difference
def subtract(a, b):
    return a - b
#Prints the difference of the two numbers by calling the function
print("The difference of", a, "and", b, "is", subtract(a, b))