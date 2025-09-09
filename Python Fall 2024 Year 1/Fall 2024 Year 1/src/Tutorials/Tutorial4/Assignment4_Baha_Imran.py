#Baha Imran
#100976804

#############################Prime or Composite#################################################
#Input (prompt the user for the number)
num = int(input("Enter a positive number:"))

#Process
while num < 0:
    print("Invalid input. Please enter a positive number.")
    num = int(input("Enter a positive number:"))
#Makes sure the user enters a positive number


#Define a function that checks if the number is prime or composite
def check_prime(num):
    if num > 1:
        for i in range(2, num):
            if (num % i) == 0:
                print(num, "is not a prime number.")
                break
            #if the number is not divisible by any number between 2 and its square root, it is prime
        else:
            print(num, "is a prime number.")
            #if the number is divisible by any number between 2 and its square root, it is not prime
    else:
        print(num, "is not a prime number.")

check_prime(num)
#Calls the function


###############################Number Guessing########################################################
import random
number = random.randint(1, 100)
#Generate Random Number between 1 and 100, & assign it to the variable number


#Ask user to guess the number
guess = int(input("Guess a number between 1 and 100: "))

#Checks if the user's guess is correct
while guess != number:    
    #if its not in the range of 1 to 100, tell them its invalid
    if guess > 100 or guess < 1:
        print("Please enter a valid number between 1 and 100")
    #if the users guess is higher than the number, tell them its too high
    elif guess > number:
        print("Too high")
    #if the users guess is lower than the number, tell them its too low
    elif guess < number:
        print("Too low")
    #ask again after telling them if its too high or too low
    guess = int(input("Guess a number between 1 and 100:"))
#if the user guesses the number, the code doesnt go in the loop and tells them they got it right
print("Congratulations! You guessed the number")

################################Sum of Numbers############################################
#Input (prompt the user for the number)
Number = int(input("Enter a positive number greater than 0:"))

#Checks if the number is greater than 0 (positive & not 0)
while Number <= 0:
    Number = int(input("Invalid input. Please enter a positive number greater than 0:"))


#Defines a function that takes in a number and returns the sum of all numbers from 1 to that number
def SumofNumbers(Number):
    Sum = 0
    for i in range(1, Number + 1):
        #Calculates the sum of all numbers from 1 to that number
        Sum = Sum + i
        #Adds the current number to the sum each time the loop runs
    return Sum

Sum = SumofNumbers(Number)
#Calls the function and prints the result
print("The sum of all numbers from 1 to", Number, "is:", Sum)

################################Two Player Dice Game############################################

import random
#initialize dice variable
dice = 0
PlayerA = input("Player A, enter your name: ")
PlayerB = input("Player B, enter your name: ")
#Prompt user to input Player A and Player B names

#Once user inputs names, start the game
while dice != 6:
    input(PlayerA + " press enter to roll.")
    dice = random.randint(1, 6)
    print(PlayerA, "rolled a", dice)
    #The dice rolls for player A and prints the result
    if dice == 6:
        print(PlayerA, "wins")
        break
    #If player A rolls a 6, player A wins and ends the loop/game


    dice = random.randint(1, 6)
    input(PlayerB + " press enter to roll.")
    print(PlayerB, "rolled a", dice)
    #The dice rolls for player B and prints the result
    if dice == 6:
        print(PlayerB, "wins")
        break
    #If player B rolls a 6, player B wins and ends the loop/game