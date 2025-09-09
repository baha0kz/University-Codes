#Baha Imran
#100976804
####################################FunctionCallCounter.py#############################################
#Initialise count to 0
count = 0
#Define the function
def increment_count():
    #Call the global variable and add 1 to it
    global count
    count += 1
#Run the function 3 times
increment_count()
increment_count()
increment_count()
#Print the result
print("The function runs", count , "times")

#####################################SquareRootCalculator.py#############################################
#import the math module
import math
#Prompt the user to enter a number
number = int(input("Enter a number:"))
#Define a function that takes in a number and returns the square root
def calculate_square_root(number) :
    #Use the math module to calculate the square root and print the result
    square_root = math.sqrt(number)
    print("Square root of", number, "is", square_root)
#Call the function
calculate_square_root(number)
#####################################AddorSubtract.py####################################################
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
####################################RollingDice.py#####################################################
#Import random module
import random
#Define the dice rolling function
def roll_dice(): 
    #Generate Random Number between 1 and 6, assign it to the variable dice & print the result
    dice = random.randint(1, 6)
    print("The number on the die is:",dice)

#Call the function
roll_dice()