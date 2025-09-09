#Import random module
import random
#Define the dice rolling function
def roll_dice(): 
    #Generate Random Number between 1 and 6, assign it to the variable dice & print the result
    dice = random.randint(1, 6)
    print("The number on the die is:",dice)

#Call the function
roll_dice()