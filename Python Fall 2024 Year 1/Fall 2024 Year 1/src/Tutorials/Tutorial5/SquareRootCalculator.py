#import the math module
import math
#Prompt the user to enter a number
number= int(input("Enter a number:"))
#Define a function that takes in a number and returns the square root
def calculate_square_root(number) :
    #Use the math module to calculate the square root and print the result
    square_root = math.sqrt(number)
    print("Square root of", number, "is", square_root)
#Call the function
calculate_square_root(number)